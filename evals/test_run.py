"""Offline tests of the evaluator, not measurements of agent behavior."""

import contextlib
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import collection
import run
from adapters import opencode


SKILL = "vv-write-for-humans"
FILES = {
    f"{SKILL}/SKILL.md": b"---\nname: vv-write-for-humans\n---\nKeep the condition.",
    f"{SKILL}/references/genres.md": b"Guide",
}


def event(kind, **part):
    return json.dumps({"sessionID": "ses_local", "type": kind, "part": part}) + "\n"


def tool(name, args, output):
    return event("tool_use", tool=name, state={"input": args, "output": output, "status": "completed"})


def load(project, body="Keep the condition.", name=SKILL):
    return tool("skill", {"id": name},
                f'<skill_content name="{name}">\n# Skill: {name}\n\n{body}\n\n'
                f"Base directory for this skill: {project / opencode.INSTALL / name}\n")


END = event("text", text="Reply") + event("step_finish", reason="stop")


class TrialTests(unittest.TestCase):
    def test_working_tree_matches_snapshot_contract(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for rel, data in FILES.items():
                path = root / "skills" / rel
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(data)
            for rel in collection.PLUGIN_FILES:
                path = root / rel
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text("not a trial input")
            self.assertEqual(collection.working_tree(root), FILES)
            for extra in ("AGENTS.md", "plugin.json", "references/extra.txt"):
                path = root / "skills" / SKILL / extra
                path.write_text("extra")
                with self.assertRaisesRegex(ValueError, "Unexpected skill material"):
                    collection.working_tree(root)
                path.unlink()
            (root / "skills" / SKILL / "references/link.md").symlink_to("genres.md")
            with self.assertRaisesRegex(ValueError, "Unexpected skill material"):
                collection.working_tree(root)

    def test_snapshot_skips_only_packaging(self):
        tree = "".join(f"100644 blob oid\t{path}\0" for path in collection.PLUGIN_FILES)
        with patch.object(collection, "git", return_value=tree.encode()):
            self.assertEqual(collection.snapshot("commit"), {})

    def test_snapshot_rejects_non_skill_files_and_symlinks(self):
        for entry in ("120000 blob oid\tskills/vv-a/SKILL.md", "100644 blob oid\tskills/vv-a/AGENTS.md"):
            with patch.object(collection, "git", return_value=entry.encode() + b"\0"):
                with self.assertRaisesRegex(ValueError, "Unexpected skill material"):
                    collection.snapshot("commit")

    def test_parent_instructions_prevent_live_calls(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(subprocess, "run") as client:
            p = Path(tmp).resolve()
            (p / "AGENTS.md").write_text("unrelated instructions")
            with self.assertRaisesRegex(ValueError, "clean TMPDIR"):
                opencode.run(p / "trial", FILES, SKILL, "task", "stub/test", 5, {})
            client.assert_not_called()

    def test_prompts_exclude_rubrics_and_other_cases(self):
        cases = run.cases("context")
        self.assertIn("If sync fails", cases["Caption"][1])
        self.assertNotIn("parser suite", cases["Caption"][1])
        self.assertNotIn("Scorecard", cases["Page"][1])
        self.assertNotIn("17 valid", run.cases("context-transfer")["Threshold"][1])
        self.assertIn("No shell, browser", run.cases("context-transfer")["Balance"][1])
        self.assertTrue(all(skill == "vv-verification" for skill, _ in run.cases("verification").values()))
        for suite in ("context", "context-transfer"):
            for name, prompt in run.cases(suite, discovery=True).values():
                self.assertNotIn(name, prompt)
                self.assertNotIn("{skill}", prompt)

    def test_trace_accounts_for_repeated_reads_without_raw_tool_text(self):
        project = Path("/tmp/fixture")
        path = f"{opencode.INSTALL}/{SKILL}/references/genres.md"
        read = tool("read", {"path": path}, "Private tool result")
        data = load(project) + read * 2 + event("reasoning", text="Private thoughts") + END
        row = opencode.parse_trace(data, project, FILES, SKILL)
        self.assertFalse(row["issues"])
        self.assertEqual(len(row["calls"]), 3)
        self.assertEqual(row["chars"], row["calls"][0]["chars"] + 2 * len("Private tool result"))
        self.assertNotIn("Private", json.dumps(row))
        self.assertEqual(row["reply"], "Reply")

    def test_progress_is_not_a_final_reply(self):
        project = Path("/tmp/fixture")
        trace = (event("step_start") + event("text", text="Checking") + load(project)
                 + event("step_finish", reason="tool-calls") + event("step_start"))
        row = opencode.parse_trace(trace + event("step_finish", reason="stop"), project, FILES, SKILL)
        self.assertIn("incomplete reply", row["issues"])
        complete = opencode.parse_trace(trace + END, project, FILES, SKILL)
        self.assertFalse(complete["issues"])
        self.assertEqual(complete["reply"], "Checking\nReply")

    def test_composed_route_checks_both_skills(self):
        project = Path("/tmp/fixture")
        other = "vv-write-for-agents"
        files = FILES | {f"{other}/SKILL.md": b"---\nname: vv-write-for-agents\n---\nNew rule."}
        trace = load(project) + load(project, "New rule.", other) + END
        row = opencode.parse_trace(trace, project, files, SKILL)
        self.assertFalse(row["issues"])
        self.assertEqual([c["path"] for c in row["calls"]], [f"{SKILL}/SKILL.md", f"{other}/SKILL.md"])
        stale = trace.replace("New rule.", "New rule. Extra text.")
        self.assertIn("wrong skill source", opencode.parse_trace(stale, project, files, SKILL)["issues"])

    def test_invalid_load_or_forbidden_call_cannot_pass(self):
        p = Path("/tmp/fixture")
        for trace, issue in (
            (END, "expected skill not loaded"),
            (load(Path("/elsewhere")) + END, "wrong skill source"),
            (load(p, "Different version") + END, "wrong skill source"),
            (load(p) + tool("skill", {"id": "vv-other"}, "") + END, "forbidden skill"),
            (load(p) + tool("read", {"path": "../answer.md"}, "secret") + END, "forbidden read"),
            (load(p) + tool("write", {}, "") + tool("shell", {}, "") + END, "forbidden tool"),
            (load(p) + event("text", text="unfinished"), "incomplete reply"),
            (load(p) + "not json\n" + END, "invalid trace"),
        ):
            with self.subTest(issue=issue):
                self.assertIn(issue, opencode.parse_trace(trace, p, FILES, SKILL)["issues"])

    def test_timeout_keeps_partial_trace_and_does_not_grade(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp).resolve()
            error = subprocess.TimeoutExpired("opencode", 5, output=load(p).encode())
            with (patch.dict(os.environ, XDG_CONFIG_HOME="/global", OPENCODE_DB="shared"),
                  patch.object(subprocess, "run", side_effect=error) as client):
                row = opencode.run(p, FILES, SKILL, "task", "stub/model", 5, {})
                env = client.call_args.kwargs["env"]
                self.assertEqual(Path(env["HOME"]).parent, p)
                self.assertNotIn("XDG_CONFIG_HOME", env)
                self.assertNotIn("OPENCODE_DB", env)
            self.assertIn("timeout", row["issues"])
            self.assertEqual(len(row["calls"]), 1)
            permissions = json.loads((p / "opencode.json").read_text())["agents"][opencode.AGENT]["permissions"]
            self.assertEqual(permissions[0], {"action": "*", "resource": "*", "effect": "deny"})
            self.assertEqual({rule["action"] for rule in permissions[1:]}, {"skill", "read"})

    def test_wrong_agent_or_variant_invalidates_a_plausible_reply(self):
        for agent, variant in ((opencode.AGENT, "max"), ("another", "max"), (opencode.AGENT, "low")):
            with self.subTest(agent=agent, variant=variant), tempfile.TemporaryDirectory() as tmp:
                p = Path(tmp).resolve()
                message = {"type": "assistant", "agent": agent,
                           "model": {"providerID": "stub", "id": "test", "variant": variant}}
                replies = [subprocess.CompletedProcess([], 0, (load(p) + END).encode()),
                           subprocess.CompletedProcess([], 0, json.dumps({"data": [message]}).encode())]
                with patch.object(subprocess, "run", side_effect=replies):
                    row = opencode.run(p, FILES, SKILL, "task", "stub/test#max", 5, {})
                self.assertEqual(not row["issues"], agent == opencode.AGENT and variant == "max")

    def test_report_rejects_bad_rows_before_printing_totals(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            row = dict(id="Caption-1-base", arm="base", session="ses_1", chars=10,
                       exit=0, calls=[], observed=["stub/test"], issues=[])
            (out / "plan.json").write_text(json.dumps([row["id"]]))
            command = [sys.executable, "-B", Path(run.__file__), "--report", out]
            for bad in ({"id": row["id"], "issues": []}, row | {"calls": [None]}, None):
                with self.subTest(bad=bad):
                    (out / "results.jsonl").write_text(json.dumps(bad))
                    result = subprocess.run(command, capture_output=True, text=True)
                    self.assertNotEqual(result.returncode, 0)
                    self.assertIn("results.jsonl:1: invalid attempt", result.stderr)
                    self.assertNotIn("Traceback", result.stderr)
                    self.assertEqual(result.stdout, "")

    def test_report_requires_matching_arms_and_complete_pairs(self):
        def attempt(key, arm):
            name = f"{key}-{arm}"
            return dict(id=name, arm=arm, session=name, chars=10, exit=0,
                        calls=[], observed=["stub/test"], issues=[])

        base = attempt("Caption-1", "base")
        candidate = attempt("Caption-1", "candidate")
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            for rows in (
                [base, candidate | {"arm": "base"}],
                [base | {"arm": "candidate"}, candidate | {"arm": "base"}],
                [base],
                [base, attempt("Caption-2", "candidate")],
                [base, candidate, base | {"session": "other"}],
            ):
                with self.subTest(rows=rows):
                    (out / "plan.json").write_text(json.dumps([r["id"] for r in rows]))
                    (out / "results.jsonl").write_text("\n".join(map(json.dumps, rows)))
                    result = subprocess.run([sys.executable, "-B", run.__file__, "--report", out],
                                            capture_output=True, text=True)
                    self.assertNotEqual(result.returncode, 0)
                    self.assertIn("pair", result.stderr)
                    self.assertEqual(result.stdout, "")

    def test_saved_report_checks_evidence_before_totals(self):
        revisions = {"base": "a" * 40, "candidate": "b" * 40}
        rows = [dict(id=f"Caption-1-{arm}", arm=arm, session=f"ses_{arm}", chars=10,
                     exit=0, calls=[], observed=["stub/test"], issues=[], model="stub/test",
                     case="Caption", client="stub", suite="context", discovery=False,
                     revision=revision, timeout=150, prompt_sha256="a" * 64)
                for arm, revision in revisions.items()]
        ids = [row["id"] for row in rows]
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            def report(change, plan):
                (out / "plan.json").write_text(json.dumps(plan))
                (out / "results.jsonl").write_text("\n".join(map(json.dumps, [rows[0], rows[1] | change])))
                return subprocess.run([sys.executable, "-B", run.__file__, "--report", out],
                                      capture_output=True, text=True)

            plan = {"ids": ids, "revisions": revisions}
            for valid in (plan, ids):
                self.assertEqual(report({}, valid).returncode, 0)
            for change in ({"case": "Other"}, {"prompt_sha256": "b" * 64}, {"timeout": 1},
                           {"client": "other"}, {"suite": "other"}, {"discovery": True},
                           {"revision": revisions["base"]}, {"model": "other/model"},
                           {"chars": -1}, {"chars": True}, {"exit": False}, {"exit": "timeout"},
                           {"exit": 1}, {"session": None}, {"calls": [{"forbidden": True}]}):
                with self.subTest(change=change):
                    result = report(change, plan)
                    self.assertEqual(result.returncode, 1)
                    self.assertNotIn("Traceback", result.stderr)
                    self.assertEqual(result.stdout, "")
            timeout = report({"exit": "timeout", "issues": ["timeout"], "observed": []}, plan)
            self.assertEqual(timeout.returncode, 1)
            self.assertRegex(timeout.stdout, r"candidate\s+1\s+1\s+0\s+1\s")

    def test_plan_and_run_with_fake_client(self):
        projects = []

        def fake(project, files, skill, prompt, model, timeout, providers):
            projects.append(project)
            row = opencode.parse_trace(load(project) + END, project, files, skill)
            return dict(row, session=f"ses_{len(projects)}", exit=0, observed=[model])

        with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stdout(io.StringIO()):
            out = Path(tmp) / "private"
            args = ["run.py", "--suite", "context", "--case", "Caption", "--base", "main",
                    "--repeat", "2", "--out", str(out), "--model", "stub/model"]
            with (patch.object(run, "resolve", side_effect=lambda ref: ref),
                  patch.object(run, "snapshot", return_value=FILES),
                  patch.object(subprocess, "check_output", return_value="opencode v2.5.1"),
                  patch.object(opencode, "run", side_effect=fake),
                  patch.object(sys, "argv", args)):
                self.assertTrue(run.main())
                self.assertFalse(out.exists())
                self.assertFalse(projects)
                args.append("--run")
                self.assertTrue(run.main())
                with self.assertRaises(FileExistsError):
                    run.main()
            self.assertEqual(len(set(projects)), 4)
            self.assertFalse(any(p.exists() for p in projects))
            rows = [json.loads(l) for l in (out / "results.jsonl").read_text().splitlines()]
            self.assertEqual([r["arm"] for r in rows], ["base", "candidate", "candidate", "base"])
            plan = json.loads((out / "plan.json").read_text())
            self.assertEqual(plan["revisions"], {"base": "main", "candidate": "HEAD"})
            ids = plan["ids"]
            grades = {ids[0]: {"first": "fail", "repair": "pass"}}
            with patch.object(sys, "argv", ["run.py", "--report", str(out)]):
                self.assertTrue(run.main())
                (out / "grades.json").write_text(json.dumps(grades))
                self.assertFalse(run.main())
            self.assertFalse(run.compare(rows, grades, ids))
            with self.assertRaisesRegex(ValueError, "incomplete"):
                run.compare(rows[:-1], {}, ids)
            rows[0]["issues"] = ["forbidden tool"]
            with self.assertRaisesRegex(ValueError, "clean attempts"):
                run.compare(rows, grades, ids)
            rows[1]["observed"] = ["other/model"]
            with self.assertRaisesRegex(ValueError, "model changed"):
                run.compare(rows, {}, ids)
