"""Check the repo-specific installation, not agent behaviour or research validity."""

import json
from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]
AGENTS = ROOT / ".agents"


class PocockSkillsTest(unittest.TestCase):
    def test_inventory_and_explicit_invocation(self):
        index = (AGENTS / "README.md").read_text(encoding="utf-8")
        names = re.findall(r"^\| \[([a-z0-9-]+)\]\(skills/\1/SKILL\.md\)", index, re.M)
        self.assertEqual(len(names), 27)
        self.assertEqual(len(set(names)), len(names))
        self.assertIn("Matt Pocock", (AGENTS / "LICENSE").read_text(encoding="utf-8"))
        for name in names:
            with self.subTest(skill=name):
                folder = AGENTS / "skills" / name
                skill = (folder / "SKILL.md").read_text(encoding="utf-8")
                start, header, body = skill.split("---\n", 2)
                self.assertEqual(start, "")
                self.assertEqual(header.splitlines()[0], "name: " + name)
                self.assertTrue(json.loads(header.splitlines()[1].removeprefix("description: ")))
                self.assertIn("disable-model-invocation: true", header.splitlines())
                policy = (folder / "agents/openai.yaml").read_text(encoding="utf-8")
                self.assertIn("policy:\n  allow_implicit_invocation: false", policy)
                self.assertIn("AGENTS.md", body)
                for target in re.findall(r"\]\(([^)#]+)\)", body):
                    if not target.startswith("https://"):
                        self.assertTrue((folder / target).is_file(), target)
