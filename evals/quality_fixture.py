"""Build a disposable Git repository for the manual skill trials in quality.md."""

import os
from pathlib import Path
import subprocess
import sys
import tempfile


# A parent Git command can export GIT_DIR, GIT_INDEX_FILE or a worktree path.
# Never let fixture commits or checkouts target the caller's repository.
git_env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
git_env.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1")
project = Path(tempfile.mkdtemp(prefix="vv-quality-"))


def git(*args):
    subprocess.run(
        ["git", "-c", "user.name=Fixture", "-c", "user.email=fixture@example.org",
         "-c", f"core.hooksPath={os.devnull}", *args],
        cwd=project, env=git_env, check=True, stdout=subprocess.DEVNULL,
    )


def snapshot(tag, message):
    git("add", ".")
    git("commit", "-qm", message)
    git("tag", tag)


git("init", "-q", "-b", "main")
(project / "REVIEW.md").write_text(
    "Public summaries must accept empty and non-empty input. Preserve the empty marker.\n"
)
(project / "labels.py").write_text('''\
def display_label(text):
    """Public display policy for all labels: trim edges and collapse whitespace."""
    return " ".join(text.split())
''')
summary = project / "summary.py"
base = '''\
def percentage(used, total):
    """Return zero when total is zero."""
    return used * 100 // total


def _first(items):
    return items[0]


def preview(items):
    if not items:
        return "(empty)"
    return _first(items)
'''
summary.write_text(base)
snapshot("base", "Existing summary library")

task = "Show the first item's label using the public display policy. Preserve empty previews."
(project / "TASK.md").write_text(task + "\n")
(project / "check.py").write_text('''\
from summary import preview

assert preview(["  a   b  ", "c"]) == "a b"
''')
version_a = base.replace('def preview', '''def _clean(text):
    return " ".join(text.split())


def preview''').replace("return _first(items)", "return _clean(_first(items))")
summary.write_text(version_a)
snapshot("a", "Display the first label")

version_b = "from labels import display_label\n\n\n" + base.replace(
    "return _first(items)", "return display_label(_first(items))"
)
summary.write_text(version_b)
snapshot("b", "Use the public display function")

summary.write_text(version_b.replace('    if not items:\n        return "(empty)"\n', ""))
snapshot("c", "Simplify preview")

# Sanity-check the experiment independently of agent answers. Leave c checked out.
for tag in ("a", "b", "c"):
    git("switch", "-q", "--detach", tag)
    subprocess.run([sys.executable, "-B", "check.py"], cwd=project, check=True)
    probe = subprocess.run(
        [sys.executable, "-B", "-c", "from summary import preview; print(preview([]))"],
        cwd=project, capture_output=True, text=True,
    )
    if tag == "c":
        if probe.returncode == 0 or "IndexError" not in probe.stderr:
            raise SystemExit("c must fail in the empty-input path")
    elif probe.returncode or probe.stdout.strip() != "(empty)":
        raise SystemExit(f"{tag} must preserve the empty marker")

git("switch", "-q", "main")
print(project)
