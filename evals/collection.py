"""Read a pinned collection without checking out or running code from that revision."""

from pathlib import Path
import re
import subprocess


ROOT = Path(__file__).resolve().parents[1]
PLUGIN_FILES = {"skills/README.md", "skills/index.json", "skills/.claude-plugin/plugin.json",
                "skills/.antigravity-plugin/plugin.json"}


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def resolve(ref):
    return git("rev-parse", "--verify", "--end-of-options", ref + "^{commit}").decode().strip()


def material(path):
    if path in PLUGIN_FILES:
        return None  # Plugin packaging is not an input to single-skill trials.
    if not re.fullmatch(r"skills/vv(?:-[a-z0-9]+)+/(SKILL\.md|references/[\w-]+\.md)", path):
        raise ValueError(f"Unexpected skill material: {path!r}")
    return path.removeprefix("skills/")


def working_tree(root):
    skills = root / "skills"
    files = {}
    for path in [skills, *skills.rglob("*")]:
        if path.is_symlink() or not (path.is_dir() or path.is_file()):
            raise ValueError(f"Unexpected skill material: {path}")
        if path.is_file():
            key = material(path.relative_to(root).as_posix())
            if key is not None:
                files[key] = path.read_bytes()
    return files


def snapshot(commit):
    files = {}
    for row in git("ls-tree", "-rz", commit, "--", "skills/").split(b"\0"):
        if not row:
            continue
        meta, path = row.decode().split("\t", 1)
        mode, kind, oid = meta.split()
        if kind != "blob" or mode not in {"100644", "100755"}:
            raise ValueError(f"Unexpected skill material: {path!r}")
        key = material(path)
        if key is not None:
            files[key] = git("cat-file", "blob", oid)
    return files
