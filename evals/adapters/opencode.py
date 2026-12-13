"""OpenCode V2 transport for disposable, source-only trials."""

import json
import os
from pathlib import Path
import re
import subprocess


AGENT = "vv-skill-trial"
INSTALL = ".opencode/skills"
VERSION = "opencode v2.5.1"


def configure(project, names, providers):
    # Standalone isolates the service, not the caller's profile or inherited project rules.
    for parent in project.parents:
        for path in (".opencode", ".agents/skills", ".claude/skills", "opencode.json",
                     "opencode.jsonc", "AGENTS.md", "CLAUDE.md"):
            if (parent / path).exists():
                raise ValueError(f"choose a clean TMPDIR: found {parent / path}")
    home = project / ".profile"
    home.mkdir()
    env = {k: v for k, v in os.environ.items() if not k.startswith(("OPENCODE_", "XDG_", "GIT_"))
           or k == "OPENCODE_API_KEY"}
    env.update(HOME=str(home), OPENCODE_DISABLE_AUTOUPDATE="1")
    permissions = [
        {"action": "*", "resource": "*", "effect": "deny"},
        {"action": "read", "resource": INSTALL + "/**", "effect": "allow"},
        *({"action": "skill", "resource": name, "effect": "allow"} for name in sorted(names)),
    ]
    config = {"agents": {AGENT: {"mode": "primary", "permissions": permissions}}, "providers": providers}
    (project / "opencode.json").write_text(json.dumps(config))
    return env


def parse_trace(stdout, project, files, expected):
    """Keep the reply and a compact action trace, never raw tool payloads or reasoning."""
    directory = project / INSTALL
    calls, issues, answers = [], [], []
    session = finish = None
    step = 0
    loaded = set()
    for line in stdout.splitlines():
        try:
            event = json.loads(line)
            kind = event["type"]
            part = event.get("part", {})
            session = session or event["sessionID"]
            if not session or event["sessionID"] != session:
                issues.append("invalid session")
            if kind == "text":
                if not isinstance(part["text"], str):
                    raise ValueError("invalid answer")
                answers.append(part["text"])
            elif kind == "step_start":
                finish = None
                step = len(answers)
            elif kind == "step_finish":
                finish = part["reason"]
            elif kind == "tool_use":
                tool, state = part["tool"], part["state"]
                call = {"tool": tool, "status": state["status"]}
                calls.append(call)
                if tool not in {"skill", "read"}:
                    issues.append("forbidden tool")
                    call["forbidden"] = True
                    continue
                args = state["input"]
                if tool == "read":
                    target = (project / args["path"]).resolve()
                    if not target.is_relative_to(directory) or target.relative_to(directory).as_posix() not in files:
                        issues.append("forbidden read")
                        call["forbidden"] = True
                        continue
                    rel = target.relative_to(directory).as_posix()
                else:
                    name = args["id"]
                    rel = name + "/SKILL.md"
                    if rel not in files:
                        issues.append("forbidden skill")
                        call["forbidden"] = True
                        continue
                call["path"] = rel
                if state["status"] != "completed":
                    issues.append("tool failed")
                    continue
                output = state["output"]
                if not isinstance(output, str):
                    raise ValueError("invalid output")
                if tool == "skill":
                    # Check the body as well as the reported path: a global copy with
                    # the same ID is not evidence that the candidate ran.
                    source = re.search(r"^Base directory for this skill: (.+)$", output, re.M)
                    body = files[rel].decode().split("---\n", 2)[2].strip()
                    prefix = f'<skill_content name="{name}">\n# Skill: {name}\n\n'
                    if (not source or Path(source[1]) != directory / name or not body
                            or output[:source.start()].rstrip() != prefix + body):
                        issues.append("wrong skill source")
                        continue
                    loaded.add(name)
                call["chars"] = len(output)
            elif kind != "reasoning":
                issues.append("error or unknown event")
        except (ValueError, KeyError, TypeError, IndexError, AttributeError):
            issues.append("invalid trace")
    if expected not in loaded:
        issues.append("expected skill not loaded")
    if finish != "stop" or not "".join(answers[step:]).strip():
        issues.append("incomplete reply")
    return {"session": session, "calls": calls, "issues": sorted(set(issues)),
            "reply": "\n".join(answers), "chars": sum(c.get("chars", 0) for c in calls)}


def observed_models(project, session, env):
    """The CLI event stream doesn't identify the model used by each assistant step."""
    if not isinstance(session, str) or not re.fullmatch(r"ses_[a-zA-Z0-9]+", session):
        return []
    try:
        command = ["opencode", "--standalone", "api", "get", f"/api/session/{session}/message?limit=200"]
        response = subprocess.run(command, cwd=project, env=env, stdin=subprocess.DEVNULL,
                                  check=True, capture_output=True, timeout=15)
        messages = json.loads(response.stdout)["data"]
        if len(messages) >= 200:
            return []  # don't certify a partially inspected session
        models = set()
        for item in messages:
            if item["type"] == "assistant":
                if item.get("agent") != AGENT:
                    return []
                model = item["model"]
                variant = "#" + model["variant"] if model.get("variant") else ""
                models.add(model["providerID"] + "/" + model["id"] + variant)
        return sorted(models)
    except (subprocess.SubprocessError, OSError, ValueError, KeyError, TypeError):
        return []


def matches_model(model, observed):
    comparable = observed if "#" in model else [m.split("#")[0] for m in observed]
    return comparable == [model]


def run(project, files, skill, prompt, model, timeout, providers):
    directory = project / INSTALL
    for rel, content in files.items():
        path = directory / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)
    env = configure(project, {p.split("/")[0] for p in files}, providers)
    command = ["opencode", "run", "--standalone", "--archived", "--format", "json",
               "--title", "VV skill trial", "--agent", AGENT, "--model", model, prompt]
    try:
        process = subprocess.run(command, cwd=project, env=env, stdin=subprocess.DEVNULL,
                                 capture_output=True, timeout=timeout)
        data, status = process.stdout, process.returncode
    except subprocess.TimeoutExpired as exc:
        data, status = exc.stdout or b"", "timeout"
    result = parse_trace(data, project, files, skill)
    result["exit"] = status
    if status:
        result["issues"].append("timeout" if status == "timeout" else "client failed")
    observed = observed_models(project, result["session"], env) if not status else []
    result["observed"] = observed
    if not status and not matches_model(model, observed):
        result["issues"].append("agent or model mismatch or unknown")
    if any(not (directory / rel).is_file() or (directory / rel).read_bytes() != content
           for rel, content in files.items()):
        result["issues"].append("installation changed")
    return result
