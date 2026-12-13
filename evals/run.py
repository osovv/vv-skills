"""Compare two committed skill collections on the same prompts. Supply --suite and
--base to preview the sessions without calling a model, or --report to read saved results."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
import tempfile

from adapters import opencode
from collection import ROOT, resolve, snapshot


PAGES = {"Balance", "Names"}


def cases(suite, discovery=False):
    """Build each prompt from the shared brief and one scenario, excluding the scorecard."""
    tables, briefs = {}, {}
    for guide in ("context", "context-transfer"):
        text = (ROOT / "evals" / (guide + ".md")).read_text()
        intro, table = text.split("| Case | Skill | Scenario |", 1)
        briefs[guide] = " ".join(line[2:] for line in intro.splitlines() if line.startswith("> "))
        for line in table.split("\n\n", 1)[0].splitlines():
            if line.startswith("| "):
                key, skill, task = (field.strip() for field in line.strip("|").split("|"))
                if key in tables:
                    raise ValueError(f"duplicate case {key}")
                tables[key] = (guide, skill, task)
    selected = {}
    for key, (guide, skill, task) in tables.items():
        if not (suite == guide or (suite == "verification" and skill == "vv-verification")):
            continue
        brief = briefs["context-transfer" if key in PAGES else "context"]
        if "{skill}" not in brief:
            raise ValueError(f"missing brief for {key}")
        if discovery:
            brief = re.sub(r"^Load the installed `\{skill\}` skill (?:first\. |and )", "", brief)
            if "{skill}" in brief or skill in task:
                raise ValueError(f"{key} names the expected skill in discovery mode")
            brief = brief[:1].upper() + brief[1:]
        selected[key] = skill, brief.format(skill=skill) + "\n\n" + task
    if not selected:
        raise ValueError("empty suite")
    return selected


def schedule(keys, repeat):
    for n in range(1, repeat + 1):
        for key in keys:
            for arm in (("base", "candidate") if n % 2 else ("candidate", "base")):
                yield f"{key}-{n}-{arm}", key, arm


def read_results(path):
    """Validate the fields used for totals so a bad row can't leave a partial report."""
    for number, line in enumerate(path.read_text().splitlines(), 1):
        try:
            row = json.loads(line)
            if not isinstance(row, dict):
                raise ValueError("expected a JSON object")
            if row["arm"] not in ("base", "candidate"):
                raise ValueError("unknown arm")
            if row["exit"] != "timeout" and type(row["exit"]) is not int:
                raise ValueError("invalid exit status")
            for key, kind in (("id", str), ("session", str | None)):
                if not isinstance(row[key], kind):
                    raise ValueError(f"invalid {key}")
            if type(row["chars"]) is not int or row["chars"] < 0:
                raise ValueError("invalid chars")
            for key, kind in (("calls", dict), ("observed", str), ("issues", str)):
                if not isinstance(row[key], list) or not all(isinstance(item, kind) for item in row[key]):
                    raise ValueError(f"invalid {key}")
            if not row["issues"] and (row["exit"] != 0 or not row["session"]
                                      or any(c.get("forbidden") for c in row["calls"])):
                raise ValueError("clean attempt contradicts status, session or calls")
        except KeyError as error:
            raise ValueError(f"{path.name}:{number}: invalid attempt: missing field {error}") from error
        except ValueError as error:
            raise ValueError(f"{path.name}:{number}: invalid attempt: {error}") from error
        yield row


def check_trials(rows, planned):
    # Older plans contain IDs only. They can establish consistency, not intended revisions.
    revisions = {}
    if isinstance(planned, dict):
        revisions = planned.get("revisions")
        if not isinstance(revisions, dict) or set(revisions) != {"base", "candidate"}:
            raise ValueError("invalid revisions in plan.json")
        planned = planned.get("ids")
    if not rows or [row["id"] for row in rows] != planned:
        raise ValueError("incomplete or unexpected run list; compare attempt IDs in results.jsonl and plan.json")
    pairs = {}
    for row in rows:
        pair, _, arm = row["id"].rpartition("-")
        if not pair or arm != row["arm"]:
            raise ValueError(f"{row['id']}: attempt ID and arm disagree in trial pair")
        arms = pairs.setdefault(pair, set())
        if arm in arms:
            raise ValueError(f"{row['id']}: duplicate arm in trial pair")
        arms.add(arm)
    for pair, arms in pairs.items():
        if arms != {"base", "candidate"}:
            raise ValueError(f"{pair}: incomplete trial pair; expected base and candidate")
    cases_seen = {}
    for row in rows:
        for key in ("case", "revision", "model", "client", "suite", "prompt_sha256"):
            if not isinstance(row.get(key), str) or not row[key].strip():
                raise ValueError(f"{row['id']}: missing or invalid {key}")
        if not re.fullmatch(r"[a-f0-9]{64}", row["prompt_sha256"]):
            raise ValueError(f"{row['id']}: invalid prompt hash")
        if type(row.get("discovery")) is not bool or type(row.get("timeout")) is not int or row["timeout"] < 1:
            raise ValueError(f"{row['id']}: invalid trial settings")
        case = row["case"]
        if not re.fullmatch(re.escape(case) + r"-[1-9]\d*-" + row["arm"], row["id"]):
            raise ValueError(f"{row['id']}: case and attempt ID disagree")
        if revisions.setdefault(row["arm"], row["revision"]) != row["revision"]:
            raise ValueError(f"{row['id']}: unexpected revision")
        for key in ("model", "client", "suite", "discovery"):
            if row[key] != rows[0][key]:
                raise ValueError(f"{row['id']}: inconsistent {key}")
        settings = row["prompt_sha256"], row["timeout"]
        if cases_seen.setdefault(case, settings) != settings:
            raise ValueError(f"{row['id']}: inconsistent prompt or timeout")


def compare(rows, grades, planned):
    check_trials(rows, planned)
    models = {tuple(r["observed"]) for r in rows if not r["issues"]}
    sessions = [r["session"] for r in rows if r["session"]]
    if len(models) > 1 or len(sessions) != len(set(sessions)):
        raise ValueError("model changed or session reused; inspect results.jsonl")
    for row in rows:
        if not row["issues"] and not opencode.matches_model(row["model"], row["observed"]):
            raise ValueError(f"{row['id']}: observed model differs from request")
    valid = {row["id"] for row in rows if not row["issues"]}
    if not isinstance(grades, dict) or grades.keys() - valid:
        raise ValueError("grade only clean attempts: use IDs from results.jsonl whose issues list is empty")
    for grade in grades.values():
        if (not isinstance(grade, dict) or grade.get("first") not in ("pass", "fail")
                or ("repair" in grade and (grade["first"] != "fail" or grade["repair"] not in ("pass", "fail")))):
            raise ValueError("set 'first' to 'pass' or 'fail'; grade 'repair' only after 'first' failed")

    print("Arm         Runs  Invalid  No load  Timeouts  Forbidden  Calls  Loaded chars  Pass  Fail  Ungraded  Recovered")
    for arm in ("base", "candidate"):
        group = [r for r in rows if r["arm"] == arm]
        clean = [r for r in group if not r["issues"]]
        scored = [grades.get(r["id"], {}) for r in clean]
        first = [grade.get("first") for grade in scored]
        print(f"{arm:<10} {len(group):5} {len(group)-len(clean):8} "
              f"{sum('expected skill not loaded' in r['issues'] for r in group):8} "
              f"{sum(r['exit']=='timeout' for r in group):9} "
              f"{sum(bool(c.get('forbidden')) for r in group for c in r['calls']):10} "
              f"{sum(len(r['calls']) for r in group):6} {sum(r['chars'] for r in clean):13} "
              f"{first.count('pass'):5} {first.count('fail'):5} {first.count(None):9} "
              f"{sum(g.get('repair') == 'pass' for g in scored):10}")
    print("Calls include invalid attempts; loaded chars exclude them. Compare matched cases only.")
    print("An ungraded reply is not a pass.")
    return len(valid) == len(rows) and all(grade["first"] == "pass" for grade in grades.values())


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--suite", choices=["context", "context-transfer", "verification"],
                        help="choose an input table or select vv-verification cases from both tables")
    parser.add_argument("--case", dest="keys", action="append", metavar="ID",
                        help="select a case by ID; repeat for more (default: all in the suite)")
    parser.add_argument("--base", help="baseline Git revision")
    parser.add_argument("--candidate", default="HEAD", help="Git revision to test (default: HEAD, not working edits)")
    parser.add_argument("--repeat", type=int, default=1, help="independent pairs per case (default: 1)")
    parser.add_argument("--timeout", type=int, help="seconds per attempt (default: 150; 240 for Balance and Names)")
    parser.add_argument("--discovery", action="store_true", help="omit the skill ID from the prompt to test selection")
    parser.add_argument("--model", help="OpenCode provider/model[#variant] for live sessions")
    parser.add_argument("--providers", type=Path, help="read the providers map from a trusted JSON file")
    parser.add_argument("--run", action="store_true", help="start model sessions; requires --model and --out")
    parser.add_argument("--out", type=Path, help="new private directory outside the checkout")
    parser.add_argument("--report", type=Path, help="summarize an existing directory, without running a model")
    args = parser.parse_args()
    if args.report:
        if args.run:
            parser.error("--report never runs a model")
        rows = list(read_results(args.report / "results.jsonl"))
        path = args.report / "grades.json"
        planned = json.loads((args.report / "plan.json").read_text())
        return compare(rows, json.loads(path.read_text()) if path.exists() else {}, planned)
    if not args.suite or not args.base or args.repeat < 1 or (args.timeout is not None and args.timeout < 1):
        parser.error("supply --suite and --base; --repeat and --timeout must be positive integers")
    tests = cases(args.suite, args.discovery)
    keys = list(dict.fromkeys(args.keys or tests))
    commits = {"base": resolve(args.base), "candidate": resolve(args.candidate)}
    sources = {arm: snapshot(commit) for arm, commit in commits.items()}
    for key in keys:
        if key not in tests:
            parser.error(f"unknown case {key} for {args.suite}")
        skill, _ = tests[key]
        if not all(skill + "/SKILL.md" in tree for tree in sources.values()):
            parser.error(f"{key} requires {skill} in both revisions; test a new or renamed skill manually")
    limits = {key: args.timeout or (240 if key in PAGES else 150) for key in keys}
    print(f"{commits['base']} vs {commits['candidate']}")
    print(", ".join(f"{key} ({limits[key]}s)" for key in keys))
    print(f"{2*args.repeat*len(keys)} fresh sessions; {'discovery' if args.discovery else 'explicit load'}; "
          f"model: {args.model or 'not selected'}", flush=True)
    if not args.run:
        print("Dry run. No model calls.")
        return True
    if not args.model or not re.fullmatch(r"[\w.-]+/[\w./:-]+(?:#[\w.-]+)?", args.model):
        parser.error("--run needs --model provider/model[#variant]")
    if not args.out or args.out.resolve().is_relative_to(ROOT):
        parser.error("--run needs a new --out directory outside this checkout")
    version = subprocess.check_output(["opencode", "--version"], text=True).strip()
    if version != opencode.VERSION:
        parser.error(f"this adapter expects {opencode.VERSION}, found {version}")
    providers = {}
    if args.providers:
        settings = json.loads(args.providers.read_text())
        if not isinstance(settings, dict) or not isinstance(settings.get("providers"), dict):
            parser.error("--providers expects a JSON object with a providers map")
        providers = settings["providers"]
    args.out.mkdir(mode=0o700)
    planned = {"ids": [attempt for attempt, _, _ in schedule(keys, args.repeat)], "revisions": commits}
    (args.out / "plan.json").write_text(json.dumps(planned))
    rows = []
    with (args.out / "results.jsonl").open("x") as log:
        for attempt, key, arm in schedule(keys, args.repeat):
            skill, prompt = tests[key]
            with tempfile.TemporaryDirectory(prefix="vv-trial-") as tmp:
                project = Path(tmp).resolve()
                if project.is_relative_to(ROOT):
                    parser.error("select a temporary directory outside the checkout")
                result = opencode.run(project, sources[arm], skill, prompt, args.model, limits[key], providers)
            result.update(id=attempt, arm=arm, case=key, revision=commits[arm],
                          suite=args.suite, discovery=args.discovery, model=args.model,
                          client=version, timeout=limits[key], prompt_sha256=sha256(prompt.encode()).hexdigest())
            print(json.dumps(result, ensure_ascii=False), file=log, flush=True)
            print(attempt, result["issues"] or "ready to grade", flush=True)
            rows.append(result)
    return compare(rows, {}, planned)


if __name__ == "__main__":
    try:
        raise SystemExit(0 if main() else 1)
    except (ValueError, OSError, subprocess.CalledProcessError) as error:
        raise SystemExit(str(error))
