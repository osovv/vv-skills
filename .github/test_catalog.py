import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from catalog import check_groupings, check_links, check_marketplace, inventory, report
from opencode_catalog import check_index, render


def skill(name, body="", description="Test skill"):
    return {f"{name}/SKILL.md": f"---\nname: {name}\ndescription: {description}\n---\n{body}".encode()}


class CatalogTests(unittest.TestCase):
    def test_opencode_versions_track_only_the_changed_skill(self):
        files = skill("vv-a") | skill("vv-b") | {"vv-a/references/help.md": b"help"}
        original = render(files)
        self.assertEqual(original, render(dict(reversed(list(files.items())))))
        first, second = json.loads(original)["skills"]
        self.assertEqual(first["files"], ["SKILL.md", "references/help.md"])
        self.assertEqual(second["files"], ["SKILL.md"])
        base = skill("vv-a") | skill("vv-b")
        for updated in (
            files | skill("vv-a", body="changed"),
            files | {"vv-a/references/help.md": b"changed"},
            base | {"vv-a/references/renamed.md": b"help"},
            base,
        ):
            a, b = json.loads(render(updated))["skills"]
            self.assertNotEqual(a["version"], first["version"])
            self.assertEqual(b, second)

    def test_opencode_check_rejects_stale_and_missing_indexes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "skills").mkdir()
            path = root / "skills/index.json"
            files = skill("vv-a")
            for content in (None, render(files | skill("vv-b")), render(skill("vv-a", body="old"))):
                if content is not None:
                    path.write_bytes(content)
                with self.assertRaisesRegex(ValueError, "opencode_catalog.py"):
                    check_index(root, files)
            path.write_bytes(render(files))
            check_index(root, files)

    def test_native_manifest_covers_all_skills(self):
        root = Path(__file__).resolve().parents[1]
        names = {p.parent.name for p in (root / "skills").glob("*/SKILL.md")}
        check_marketplace(root, names)
        for changed in (names | {"vv-new"}, names - {"vv-review"}):
            with self.assertRaisesRegex(ValueError, "plugin.json"):
                check_marketplace(root, changed)

    def test_groupings_cover_the_inventory_once(self):
        def check(*groups):
            check_groupings({"groupings": [{"skills": g} for g in groups]}, {"vv-a", "vv-b"})

        check(["vv-b"], ["vv-a"])
        for groups, reason in [
            ((["vv-a"],), "missing.*vv-b"),
            ((["vv-a", "vv-b", "vv-old"],), "unknown.*vv-old"),
            ((["vv-a", "vv-b"], ["vv-a"]), "duplicate"),
            ((["vv-a", "vv-a", "vv-b"],), "duplicate"),
            ((["vv-a", "vv-b"], None), "invalid"),
        ]:
            with self.subTest(groups=groups), self.assertRaisesRegex(ValueError, reason):
                check(*groups)

    def test_missing_base_reports_the_requested_revision(self):
        check = Path(__file__).with_name("check.py")
        result = subprocess.run([sys.executable, "-B", check], text=True, capture_output=True,
                                env={**os.environ, "SKILLS_BASE": "no-such-vv-base-ref"})
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("SKILLS_BASE='no-such-vv-base-ref'", result.stderr)
        self.assertNotIn("Traceback", result.stderr)

    def test_metadata_identifies_the_installed_skill(self):
        for invalid in (skill("vv-a", description="''"), skill("vv-a", description="x" * 1025),
                        skill("vv--a"), {"vv-b/SKILL.md": skill("vv-a")["vv-a/SKILL.md"]}):
            with self.assertRaises(ValueError):
                inventory(invalid)

    def test_reference_must_exist_here_and_be_reachable(self):
        a = skill("vv-a", "Open `references/example.md` for exports.")
        b = skill("vv-b", "[Example](references/example.md)")
        guide = {"vv-b/references/example.md": b"An example"}
        inventory(b | guide)
        with self.assertRaisesRegex(ValueError, "missing references"):
            inventory(a | b | guide)
        with self.assertRaisesRegex(ValueError, "unlinked references"):
            inventory(skill("vv-b", "```md\nreferences/example.md\n```") | guide)

    def test_bad_sibling_in_metadata_or_guide(self):
        with self.assertRaisesRegex(ValueError, "unknown sibling"):
            inventory(skill("vv-a", description="Use vv-removed instead"))
        with self.assertRaisesRegex(ValueError, "unknown sibling"):
            inventory(skill("vv-a", "`references/a.md`") | {"vv-a/references/a.md": b"See `vv-typo`."})

    def test_graph_and_size_deltas_are_information(self):
        old = inventory(skill("vv-a", "Use vv-b") | skill("vv-b"))
        new = inventory(skill("vv-a", "Use vv-c\n" + "x" * 25000) | skill("vv-c"))
        summary = report(new, old)
        self.assertIn("+vv-c, −vv-b", summary)
        self.assertIn("vv-b | 0 | 0 | 0 | -", summary)
        self.assertIn("bodies +25001", summary)
        self.assertIn("2 skills, 20 description characters", summary)

    def test_local_links_and_anchors_ignore_examples(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            source = root / "README.md"
            target = root / "guide.md"
            source.write_text("[`link`](guide.md#some-title)\n`[example](absent.md)`\n")
            target.write_text("# Some title!\n[back](#some-title)\n")
            check_links(root)
            target.write_text("~~~markdown\n# Some title\n~~~\n")
            with self.assertRaisesRegex(ValueError, "missing heading"):
                check_links(root)
            target.unlink()
            with self.assertRaisesRegex(ValueError, "missing target"):
                check_links(root)
