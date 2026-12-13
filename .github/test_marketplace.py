import json
from pathlib import Path
import tempfile
import unittest

from build_marketplace import ROOT, build
from collection import resolve, snapshot


class MarketplaceTests(unittest.TestCase):
    def test_both_catalogs_install_the_same_clean_plugin(self):
        with tempfile.TemporaryDirectory() as tmp:
            market = Path(tmp) / "market"
            build(market)

            def entry(path):
                catalog = json.loads((market / path).read_text())
                self.assertEqual(catalog["name"], "osovv")
                item, = catalog["plugins"]
                self.assertEqual(item["name"], "vv-skills")
                return item["source"]

            claude = ".claude-plugin/marketplace.json"
            codex = ".agents/plugins/marketplace.json"
            source = entry(claude)
            self.assertEqual(source, "./plugins/vv-skills")
            self.assertEqual(entry(codex), {"source": "local", "path": source})
            root = market / source
            expected = {market / claude, market / codex, root / "LICENSE"}
            commit = resolve("HEAD")
            for client in ("claude", "codex", "antigravity"):
                manifest = root / f".{client}-plugin/plugin.json"
                expected.add(manifest)
                data = json.loads(manifest.read_text())
                self.assertEqual(data["name"], "vv-skills")
                self.assertIn(commit[:12], data["version"])
                if client == "codex":
                    self.assertEqual(data["skills"], "./skills/")
            for path, data in snapshot(commit).items():
                target = root / "skills" / path
                expected.add(target)
                self.assertEqual(target.read_bytes(), data)
            self.assertEqual({p for p in market.rglob("*") if p.is_file()}, expected)
            with self.assertRaises(FileExistsError):
                build(market)
            with self.assertRaisesRegex(ValueError, "outside"):
                build(ROOT)
