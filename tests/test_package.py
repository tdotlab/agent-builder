"""Checks the parts a host reads before it can offer a skill. Standard library only."""

import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILLS = sorted((ROOT / "skills").iterdir())


def load(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


class PackageTests(unittest.TestCase):
    def test_manifests_agree(self):
        portable, codex = load("plugin.json"), load(".codex-plugin/plugin.json")
        for key in ("name", "version", "description"):
            self.assertEqual(portable[key], codex[key], key)
        self.assertTrue((ROOT / codex["skills"]).is_dir())
        self.assertIn(f"Version: {codex['version']}", (ROOT / "README.md").read_text(encoding="utf-8"))
        self.assertIn(f"## {codex['version']} ", (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"))

    def test_marketplace_points_at_this_plugin(self):
        (entry,) = load(".agents/plugins/marketplace.json")["plugins"]
        source = ROOT / entry["source"]["path"]
        manifest = json.loads((source / ".codex-plugin" / "plugin.json").read_text(encoding="utf-8"))
        self.assertEqual(entry["name"], manifest["name"])

    def test_every_skill_can_be_loaded(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        for skill in SKILLS:
            with self.subTest(skill.name):
                text = (skill / "SKILL.md").read_text(encoding="utf-8")
                header = re.match(r"---\nname: (\S+)\ndescription: (.+)\n---\n", text)
                self.assertIsNotNone(header, "needs a name and a one-line description")
                self.assertEqual(header[1], skill.name)
                self.assertLessEqual(len(header[2]), 1024)
                self.assertNotIn(": ", header[2], "an unquoted colon breaks the YAML header")
                self.assertIn(f"**{skill.name}**", readme)

    def test_references_exist_and_are_used(self):
        for skill in SKILLS:
            linked = set(re.findall(r"`(references/[^`]+)`", (skill / "SKILL.md").read_text(encoding="utf-8")))
            shipped = {p.relative_to(skill).as_posix() for p in skill.glob("references/*")}
            with self.subTest(skill.name):
                self.assertEqual(linked, shipped)


if __name__ == "__main__":
    unittest.main()
