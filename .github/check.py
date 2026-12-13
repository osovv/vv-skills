"""Check the index, skill metadata, references and a project-local install."""

import json
import os
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory

from catalog import check_groupings, check_links, check_marketplace, inventory, report
from opencode_catalog import check_index


root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / "evals"))
from collection import PLUGIN_FILES, resolve, snapshot, working_tree

skills = root / "skills"
readme = (root / "README.md").read_text()

try:
    files = working_tree(root)
    current = inventory(files)
    check_index(root, files)
    check_marketplace(root, current)
    check_groupings(json.loads((root / "skills.sh.json").read_text()), current)
    check_links(root)
    base = os.environ.get("SKILLS_BASE")
    summary = report(current, inventory(snapshot(resolve(base)), validate=False) if base else None)
except subprocess.CalledProcessError:
    raise SystemExit(f"Cannot read SKILLS_BASE={base!r}. Fetch the revision or select a local commit.")
except ValueError as error:
    raise SystemExit(str(error))
print(summary, flush=True)
if os.environ.get("GITHUB_STEP_SUMMARY"):
    with open(os.environ["GITHUB_STEP_SUMMARY"], "a") as out:
        print(summary, file=out)

packaging = {Path(p).parts[1] for p in PLUGIN_FILES}
for folder in sorted(skills.iterdir()):
    if folder.name in packaging:
        continue
    name = folder.name
    entry = folder / "SKILL.md"
    if name not in current:
        raise SystemExit(f"{entry}: missing skill entry")
    if readme.count(f"[{name}](skills/{name}/SKILL.md)") != 1:
        raise SystemExit(f"Expected one README entry for {name}")

legacy_path = re.compile(
    r"\.vv/\S*\.xml\b|\b(?:spec|plan|design-context|handoff)(?:-template)?\.xml\b"
)
for path in skills.rglob("*.md"):
    if legacy_path.search(path.read_text()):
        raise SystemExit(f"{path}: stale VV artifact path; use Markdown")

for name in ("spec", "plan"):
    path = skills / f"vv-{name}" / "references" / f"{name}-template.md"
    if not re.match(r"^# .+\n\n\*\*Status:\*\* draft\n", path.read_text()):
        raise SystemExit(f"{path}: start new documents as drafts below the title")

with TemporaryDirectory() as project:
    subprocess.run(
        ["npx", "--yes", "skills@1.10.1", "add", str(root),
         "--skill", "*", "-a", "codex", "claude-code", "-y"],
        cwd=project, check=True, env={**os.environ, "DISABLE_TELEMETRY": "1"},
    )
    for target in (".agents", ".claude"):
        installed = Path(project) / target / "skills"
        if {p.name for p in installed.iterdir()} != current.keys():
            raise SystemExit(f"{installed}: installed skill names differ from the catalog")
        for name in current:
            subprocess.run(["diff", "-qr", skills / name, installed / name], check=True)
