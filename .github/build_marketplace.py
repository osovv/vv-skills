"""Build a standalone local marketplace from the checked-out Git commit."""

import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "evals"))
from collection import git, resolve, snapshot


def build(destination):
    if destination.resolve().is_relative_to(ROOT):
        raise ValueError("Choose a destination outside the checkout")
    commit = resolve("HEAD")
    skills = snapshot(commit)
    if not skills:
        raise ValueError("No committed skills found")
    plugin = {
        "name": "vv-skills",
        "description": "Plan changes, review code and verify results against your project's rules.",
        "version": f"0.0.0-dev.g{commit[:12]}",
    }
    entry = {"name": plugin["name"], "description": plugin["description"]}
    source = "./plugins/vv-skills"
    manifests = {
        ".claude-plugin/marketplace.json": {
            "name": "osovv",
            "description": plugin["description"],
            "owner": {"name": "osovv"},
            "plugins": [{**entry, "source": source}],
        },
        ".agents/plugins/marketplace.json": {
            "name": "osovv",
            "plugins": [{
                "name": plugin["name"],
                "source": {"source": "local", "path": source},
                "policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"},
                "category": "Productivity",
            }],
        },
        f"{source}/.claude-plugin/plugin.json": {**plugin, "author": {"name": "osovv"}},
        f"{source}/.codex-plugin/plugin.json": {**plugin, "skills": "./skills/"},
        f"{source}/.antigravity-plugin/plugin.json": {**plugin, "displayName": "VV Skills"},
    }
    destination.mkdir(parents=True, exist_ok=False)
    for path, data in manifests.items():
        target = destination / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(json.dumps(data, indent=2) + "\n")
    root = destination / source
    (root / "LICENSE").write_bytes(git("show", f"{commit}:LICENSE"))
    for path, content in skills.items():
        target = root / "skills" / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(content)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path, help="new directory outside the checkout")
    args = parser.parse_args()
    try:
        build(args.destination)
    except (OSError, ValueError) as error:
        parser.error(str(error))
