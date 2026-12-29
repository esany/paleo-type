"""Check the repo-specific installation, not agent behaviour or research validity."""

import csv
import hashlib
import json
from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]
AGENTS = ROOT / ".agents"


def inventory():
    with (AGENTS / "pocock.tsv").open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def git_blob(data):
    return hashlib.sha1(b"blob %d\0" % len(data) + data, usedforsecurity=False).hexdigest()


def differences(files, rows):
    expected = {r["path"]: r["project_blob"] for r in rows if r["project_blob"] != "-"}
    return {path for path in files.keys() | expected.keys()
            if path not in files or git_blob(files[path]) != expected.get(path)}


def unexpected(entries, manifest_names):
    return set(entries) - manifest_names - {"savesax", "methodenwahl"}


class PocockSkillsTest(unittest.TestCase):
    def test_inventory_and_explicit_invocation(self):
        index = (AGENTS / "README.md").read_text(encoding="utf-8")
        names = re.findall(r"^\| \[([a-z0-9-]+)\]\(skills/\1/SKILL\.md\)", index, re.M)
        self.assertEqual(len(names), 27)
        self.assertEqual(len(set(names)), len(names))
        self.assertEqual(set(names), {r["path"].split("/")[0] for r in inventory()})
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

    def test_project_files_against_reviewed_inventory(self):
        rows = inventory()
        self.assertEqual(len(rows), 78)
        self.assertEqual(len({r["path"].casefold() for r in rows}), len(rows))
        self.assertEqual(sum(r["project_blob"] == "-" for r in rows), 18)
        self.assertEqual(git_blob((AGENTS / "LICENSE").read_bytes()),
                         "f1dd2c09108dde1a5f56097cee8461b3ea834499")
        names = {r["path"].split("/")[0] for r in rows}
        self.assertEqual(len(names), 27)
        root = AGENTS / "skills"
        files = {path.relative_to(root).as_posix(): path.read_bytes()
                 for name in names for path in (root / name).rglob("*") if path.is_file()}
        self.assertEqual(differences(files, rows), set())
        path = "ask-matt/SKILL.md"
        missing = files.copy()
        del missing[path]
        self.assertEqual(differences(missing, rows), {path})
        swapped = dict(files)
        swapped[path] = files["teach/SKILL.md"]
        self.assertEqual(len(swapped), len(files))
        self.assertEqual(differences(swapped, rows), {path})

    def test_selection_route_resolves_without_enabling_the_router(self):
        # Validate navigation and invocation policy only. Usage needs a host probe.
        entry = ROOT / "AGENTS.md"
        guide = AGENTS / "skills/methodenwahl/SKILL.md"
        router = AGENTS / "skills/ask-matt/SKILL.md"

        def linked(source, target):
            links = re.findall(r"\]\(([^)#]+)\)", source.read_text(encoding="utf-8"))
            return any((source.parent / path).resolve() == target.resolve()
                       for path in links if not path.startswith("https://"))

        for source, target in ((entry, guide), (entry, router), (guide, router)):
            with self.subTest(source=source.name, target=target.parent.name):
                self.assertTrue(target.is_file())
                self.assertTrue(linked(source, target))
        self.assertFalse(linked(guide, guide.parent / "missing/SKILL.md"))

    def test_claude_uses_the_same_project_skills_and_rules(self):
        bridge = ROOT / ".claude/skills"
        self.assertTrue(bridge.is_symlink())
        self.assertEqual(bridge.readlink().as_posix(), "../.agents/skills")
        self.assertEqual(bridge.resolve(strict=True), (AGENTS / "skills").resolve(strict=True))
        self.assertEqual((ROOT / "CLAUDE.md").read_text(encoding="utf-8").strip(), "@AGENTS.md")

    def test_local_routes_are_separate(self):
        root = AGENTS / "skills"
        names = {r["path"].split("/")[0] for r in inventory()}
        extras = {"savesax", "methodenwahl"}
        installed = {p.parent.name for p in root.glob("*/SKILL.md")}
        self.assertEqual(unexpected(installed, names), set())
        self.assertTrue(extras <= installed)
        self.assertTrue(names.isdisjoint(extras))
        # Foreign additions and case collisions must be visible outside the manifest.
        for added in ("unknown-skill", "Ask-Matt"):
            altered = installed | {added}
            self.assertEqual(unexpected(altered, names), {added})
        guide = root / "methodenwahl" / "SKILL.md"
        self.assertIn(guide.relative_to(ROOT).as_posix(), (ROOT / "AGENTS.md").read_text("utf-8"))
        self.assertIn("allow_implicit_invocation: true",
                      (guide.parent / "agents/openai.yaml").read_text("utf-8"))

        def explicit_only(policy):
            return re.findall(r"^\s*allow_implicit_invocation:\s*(.+)$", policy, re.M) == ["false"]

        for name in names:
            policy = (root / name / "agents/openai.yaml").read_text("utf-8")
            self.assertTrue(explicit_only(policy), name)
            self.assertFalse(explicit_only(policy.replace("false", "true")), name)
