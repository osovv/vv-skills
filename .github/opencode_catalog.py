"""Generate the OpenCode HTTP catalog from the same files used for trials."""

from hashlib import sha256
import json
from pathlib import Path
import sys


def render(files):
    groups = {}
    for path, content in sorted(files.items()):
        name, relative = path.split("/", 1)
        groups.setdefault(name, {})[relative] = sha256(content).hexdigest()

    entries = []
    for name, hashes in groups.items():
        if "SKILL.md" not in hashes:
            raise ValueError(f"{name}: missing SKILL.md")
        # A rename changes the cache key even when the file bytes stay the same.
        version = sha256(json.dumps(hashes, separators=(",", ":")).encode()).hexdigest()
        entries.append({"name": name, "version": version, "files": list(hashes)})
    return (json.dumps({"skills": entries}, indent=2) + "\n").encode()


def check_index(root, files):
    path = root / "skills/index.json"
    if not path.is_file() or path.read_bytes() != render(files):
        raise ValueError("Missing or stale skills/index.json; run python3 -B .github/opencode_catalog.py")


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "evals"))
    from collection import ROOT, working_tree

    (ROOT / "skills/index.json").write_bytes(render(working_tree(ROOT)))
