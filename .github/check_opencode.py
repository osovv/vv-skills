"""Install and update the real plugin in a disposable OpenCode profile, without a model."""

import json
import os
from pathlib import Path
import shutil
import socket
import subprocess
import tempfile
import time
from urllib.parse import urlencode

import yaml


ROOT = Path(__file__).resolve().parents[1]


def check(tmp):
    source, home = tmp / "source", tmp / "home"
    source.mkdir()
    home.mkdir()
    env = {"HOME": str(home), "PATH": os.environ["PATH"], "OPENCODE_DISABLE_AUTOUPDATE": "1"}

    def run(*args, cwd=home):
        return subprocess.check_output(args, cwd=cwd, env=env, text=True, timeout=60)

    def git(*args):
        run("git", "-c", "user.name=Fixture", "-c", "user.email=fixture@example.org",
            "-c", "core.hooksPath=/dev/null", *args, cwd=source)

    def oc(*args):
        return run("opencode", *args)

    # Location setup and plugin replacement are asynchronous.
    def wait_for(predicate, directory=home):
        query = urlencode({"location[directory]": str(directory)})
        deadline = time.monotonic() + 30
        while time.monotonic() < deadline:
            data = json.loads(oc("api", "get", f"/api/skill?{query}"))["data"]
            rows = {s["id"]: s for s in data if s["id"].startswith("vv-")}
            if predicate(rows):
                return rows
            time.sleep(0.2)
        raise RuntimeError(f"OpenCode did not load expected skills: {sorted(rows)}")

    for file in ("package.json", "opencode.mjs", "README.md", "LICENSE"):
        shutil.copyfile(ROOT / file, source / file)
    shutil.copytree(ROOT / "skills", source / "skills")
    (source / "not-for-install.txt").write_text("contributor material")
    git("init", "-q", "-b", "main")
    git("add", ".")
    git("commit", "-qm", "Initial plugin")
    target = f"git+{source.as_uri()}#main"
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]
    oc("service", "set", "port", str(port))
    oc("plugin", "add", target)
    oc("service", "start")
    try:
        entries = {p.parent.name: p for p in (source / "skills").glob("vv-*/SKILL.md")}
        rows = wait_for(lambda data: data.keys() == entries.keys())
        for name, entry in entries.items():
            row = rows[name]
            _, header, body = entry.read_text().split("---\n", 2)
            assert row["description"] == yaml.safe_load(header)["description"], name
            assert row["content"].strip() == body.strip(), name
            installed = Path(row["path"])
            assert installed.is_relative_to(home) and installed.read_bytes() == entry.read_bytes(), name
            for guide in entry.parent.glob("references/*.md"):
                assert (installed.parent / "references" / guide.name).read_bytes() == guide.read_bytes(), guide

        # A reference-only change must be visible without a version bump or a service restart.
        name = "vv-improve-context"
        package = Path(rows[name]["path"]).parents[2]
        assert not (package / "not-for-install.txt").exists()
        ref = Path("references/eval.md")
        guide = entries[name].parent / ref
        guide.write_text(guide.read_text() + "\nUpdated fixture reference.\n")
        git("commit", "-qam", "Update one reference")
        print(oc("plugin", "update", target).strip())
        def refreshed(data):
            if data.keys() != entries.keys():
                return False
            path = Path(data[name]["path"]).parent / ref
            return path.is_file() and path.read_bytes() == guide.read_bytes()

        updated = wait_for(refreshed)
        path = Path(updated[name]["path"]).parent / ref
        assert oc("api", "get", f"/api/fs/read/{path}").strip() == guide.read_text().strip()

        project = tmp / "project"
        override = project / ".opencode/skills/vv-review/SKILL.md"
        override.parent.mkdir(parents=True)
        override.write_text("---\nname: vv-review\ndescription: Local review\n---\nLocal rules.\n")
        local = wait_for(lambda data: data.keys() == entries.keys(), project)
        assert Path(local["vv-review"]["path"]) == override
        print(f"Verified {len(entries)} skills, live reference update and project override")
    finally:
        oc("service", "stop")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory(prefix="vv-opencode-") as directory:
        check(Path(directory).resolve())
