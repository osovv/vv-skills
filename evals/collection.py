"""Read a pinned collection without checking out or running code from that revision."""

from pathlib import Path
import re
import subprocess


ROOT = Path(__file__).resolve().parents[1]


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def resolve(ref):
    return git("rev-parse", "--verify", "--end-of-options", ref + "^{commit}").decode().strip()


def snapshot(commit):
    files = {}
    for row in git("ls-tree", "-rz", commit, "--", "skills/").split(b"\0"):
        if not row:
            continue
        meta, path = row.decode().split("\t", 1)
        mode, kind, oid = meta.split()
        if (kind != "blob" or mode not in {"100644", "100755"}
                or not re.fullmatch(r"skills/vv-[a-z0-9-]+/(SKILL\.md|references/[\w-]+\.md)", path)):
            raise ValueError(f"Unexpected skill material: {path!r}")
        files[path.removeprefix("skills/")] = git("cat-file", "blob", oid)
    return files
