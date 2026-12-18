import json
import tempfile
import unittest
from pathlib import Path

from plugin_skill import ROOT, link, locate


class PluginSkills(unittest.TestCase):
    def test_single_owner(self):
        data = json.loads((ROOT / "third-party-skills.json").read_text())
        snapshots = {name for entries in data["sources"].values() for name in entries}
        managed = set()
        for provider in data["pluginSources"].values():
            for name, path in provider["skills"].items():
                self.assertNotIn(name, snapshots | managed)
                self.assertFalse((ROOT / name / "SKILL.md").exists(), name)
                self.assertEqual(Path(path).parts[-2:], (name, "SKILL.md"))
                managed.add(name)
        self.assertIn("ask-matt", managed)
        self.assertIn("resolving-merge-conflicts", snapshots)

    def test_mirror_uses_only_declared_source_and_preserves_overrides(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp).resolve()
            target = home / "client/skills"
            target.mkdir(parents=True)
            source = home / "publisher/skills/example/SKILL.md"
            providers = {"demo/skills": {"roots": ["missing", "publisher"],
                                         "skills": {"example": "skills/example/SKILL.md"}}}
            with self.assertRaises(FileNotFoundError):
                locate("example", providers, home)
            source.parent.mkdir(parents=True)
            source.write_text("one")
            self.assertEqual(locate("example", providers, home), source)
            mirror = link(source, target, home)
            source.write_text("two")
            self.assertEqual((mirror / "SKILL.md").read_text(), "two")
            self.assertEqual(link(source, target, home), mirror)
            mirror.unlink()
            mirror.mkdir()
            with self.assertRaises(FileExistsError):
                link(source, target, home)
            with self.assertRaises(ValueError):
                link(source, home / ".agents/skills", home)
            with self.assertRaises(ValueError):
                locate("../example", providers, home)
