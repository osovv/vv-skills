"""Check the index, skill metadata, references and a project-local install."""

import os
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory

import yaml


root = Path(__file__).resolve().parents[1]
skills = root / "skills"
readme = (root / "README.md").read_text()

for link in re.findall(r"\]\(([^)]+)\)", readme):
    if "://" not in link and not (root / link).is_file():
        raise SystemExit(f"Broken README link: {link}")

for folder in sorted(skills.iterdir()):
    name = folder.name
    entry = folder / "SKILL.md"
    text = entry.read_text()
    header = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not header:
        raise SystemExit(f"{entry}: missing frontmatter")
    meta = yaml.safe_load(header[1])
    if not re.fullmatch(r"vv(-[a-z0-9]+)+", name) or len(name) > 64 or meta.get("name") != name:
        raise SystemExit(f"{entry}: invalid or mismatched name")
    description = meta.get("description")
    if not isinstance(description, str) or not description.strip() or len(description) > 1024:
        raise SystemExit(f"{entry}: invalid description")
    if readme.count(f"[{name}](skills/{name}/SKILL.md)") != 1:
        raise SystemExit(f"Expected one README entry for {name}")
    for ref in re.findall(r"references/[\w-]+\.md", text):
        # The spec and plan optionally use vv-verification's terminology.
        owner = folder
        if name in {"vv-spec", "vv-plan"} and ref in {"references/oracles.md", "references/evidence.md"}:
            owner = skills / "vv-verification"
        if not (owner / ref).is_file():
            raise SystemExit(f"{entry}: missing {ref}")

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
        subprocess.run(["diff", "-qr", skills, Path(project) / target / "skills"], check=True)
