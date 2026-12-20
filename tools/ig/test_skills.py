"""Offline discovery and handoff checks for the studio marketing guides."""

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLAUDE = ROOT / ".claude/skills"
CODEX = ROOT / ".agents/skills"
HANDOFFS = {
    "1-trends-ideas.md": {"competitor-profiling", "content-strategy"},
    "2-scriptwriter.md": {"social"},
    "3-editor.md": {"social"},
    "4-analytics-comments.md": {"customer-research"},
}
SKILLS = {"seo-audit"}.union(*HANDOFFS.values())


class MarketingSkills(unittest.TestCase):
    def test_shared_discovery(self):
        router = (CLAUDE / "skill-router/SKILL.md").read_text()
        for name in SKILLS:
            with self.subTest(name=name):
                skill = CLAUDE / name / "SKILL.md"
                self.assertTrue(skill.samefile(CODEX / name / "SKILL.md"))
                header = skill.read_text().split("---", 2)[1].splitlines()
                self.assertIn(f"name: {name}", header)
                self.assertTrue(any(line.startswith("description: ") and
                                    line[13:].strip() for line in header))
                self.assertIn(f"| `{name}` |", router)

    def test_handoffs(self):
        coordinator = (CODEX / "ig-agents/SKILL.md").read_text()
        for name in SKILLS:
            self.assertIn(f"../{name}/SKILL.md", coordinator)
        for agent, expected in HANDOFFS.items():
            with self.subTest(agent=agent):
                guide = (CODEX / "ig-agents/agents" / agent).read_text()
                links = set(re.findall(r"\.\./\.\./([\w-]+)/SKILL\.md", guide))
                self.assertEqual(links & SKILLS, expected)

    def test_local_references(self):
        for name in SKILLS | {"ig-agents"}:
            for guide in (CLAUDE / name).rglob("*.md"):
                for dest in re.findall(r"\]\(([^)]+)\)", guide.read_text()):
                    path = dest.partition("#")[0]
                    if path and "://" not in path:
                        with self.subTest(file=guide, link=dest):
                            self.assertTrue((guide.parent / path).is_file())

    def test_evaluation_files(self):
        for name in SKILLS:
            with self.subTest(name=name):
                data = json.loads((CODEX / name / "evals/evals.json").read_text())
                self.assertEqual(data["skill_name"], name)
                cases = data["evals"]
                self.assertEqual(len({case["id"] for case in cases}), len(cases))
                self.assertTrue(any(re.search("[Ա-Ֆա-ֆ]", case["prompt"]) for case in cases))
                for case in cases:
                    self.assertTrue(case["prompt"] and case["expected_output"] and case["assertions"])
