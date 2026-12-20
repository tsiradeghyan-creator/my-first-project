import json
import tempfile
import unittest
from datetime import date, datetime
from pathlib import Path
from unittest.mock import patch

import team
from board import Board, DESIGN, PAGES, POSTED, STAGES

IDEA = dict(slot=1, title="reel «Կինոդաս»", hook1="Առաջին", hook2="Երկրորդ", format="reel",
            why="Peer example", material="handout", cta="keyword", keyword="ՍՑԵՆԱՐ",
            risk="rights", source="https://www.instagram.com/reel/Example/",
            observed="2026-12-17", test="saves per view")
POST = "posted --confirmed --url https://instagram.com/reel/Test/ --published 2026-12-19 --footage original"
NOTE = "- 2026-12-14 (agent 4) · references M-1218-2 and **M-1215-B**\n"


class TeamTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.ig = self.root / "ig"
        base = "".join(f"## {name}\n\n" for name in STAGES[:-1])
        for page in PAGES.values():
            (self.ig / page).mkdir(parents=True)
            (self.ig / page / "board.md").write_text(base)
        self.path = self.ig / PAGES["M"] / "board.md"
        self.path.write_text(base.replace(f"## {DESIGN}\n",
            f"## {DESIGN}\n- **M-1215-B · Night**\n- **M-1207-1 · Old** **Blocked:** facts\n") + NOTE)
        self.lessons = self.ig / "learnings.md"
        self.lessons.write_text("## @maghakianscripts\n\n## @ani_maghaqia\n")
        (self.ig / "analytics.md").write_text("## Շաբաթ 2026-12-07 … 2026-12-14 (agent 4)\n")
        clock = patch("team.datetime")
        clock.start().now.return_value = datetime(2026, 12, 20)
        self.addCleanup(clock.stop)

    def cli(self, command):
        return team.run(team.parser().parse_args(command.split()), self.root)

    def add(self, *items, apply=True):
        path = self.root / "draft.json"
        path.write_text(json.dumps(items))
        return self.cli(f"add M 2026-12-18 {path}" + (" --apply" if apply else ""))

    def test_partial_retry_after_approval_and_ambiguous_id(self):
        original = self.path.read_bytes()
        self.assertEqual(["M-1218-1"], self.add(IDEA, apply=False)["changed_cards"])
        self.assertEqual(original, self.path.read_bytes())
        self.add(IDEA)
        for key in ("M1", "M-1218-1 --batch 2026-12-16"):
            with self.assertRaises(ValueError):
                self.cli(f"move {key} approve --confirmed --apply")
        self.cli("move M1 approve --batch 2026-12-18 --confirmed --apply")
        with self.assertRaises(ValueError):
            self.add(dict(IDEA, risk="changed"))
        second = dict(IDEA, slot=2, title="Նոր թեմա")
        self.assertEqual(["M-1218-2"], self.add(IDEA, second)["changed_cards"])
        self.assertFalse(self.add(IDEA, second)["changed_cards"])
        page = self.cli("status")["pages"]["M"]
        self.assertEqual(["M-1218-1"], page["write_script"])
        self.assertEqual([f"M-1218-{n}" for n in (3, 4, 5)], page["missing_last_scheduled"])
        self.assertTrue(self.path.read_text().endswith(NOTE))

    def test_invalid_input_leaves_board_intact(self):
        before = self.path.read_bytes()
        for batch in ((IDEA, IDEA), (IDEA, dict(IDEA, slot=2, title="ԿԻՆՈԴԱՍ")),
                      (dict(IDEA, source="file:///secret"),), (dict(IDEA, observed="2026-12-19"),),
                      (dict(IDEA, source="https://example.org/?key=test"),)):
            with self.assertRaises(ValueError):
                self.add(*batch)
        self.assertEqual(before, self.path.read_bytes())
        for key in ("A-1215-B", "M-1215-B", "M-1232-1"):
            with self.assertRaises(ValueError):
                Board("M", self.path.read_text() + f"- **{key} · extra**\n")

    def test_gates_and_keyword_draft(self):
        self.add(IDEA)

        def step(action):
            self.cli(f"move M-1218-1 {action} --apply")

        for invalid in ("approve", "script --ref text", "edit --ref out --qc --confirmed", POST):
            with self.assertRaises(ValueError):
                step(invalid)
        step("approve --confirmed")
        (self.ig / "comments").mkdir()
        dm = self.ig / "comments/ՍՑԵՆԱՐ.md"
        dm.write_text(" ")
        for invalid in ("script --ref text", "script --ref text --keyword -"):
            with self.assertRaises(ValueError):
                step(invalid)
        dm.write_text("Ուղեցույց")
        step("script --ref text")
        for invalid in ("edit --ref out --qc", "edit --ref out --confirmed", "script --ref changed"):
            with self.assertRaises(ValueError):
                step(invalid)
        step("edit --ref out --qc --confirmed")
        for invalid in (POST.replace("--confirmed", ""), POST.replace("instagram.com", "example.org"),
                        POST.replace("12-19", "12-21")):
            with self.assertRaises(ValueError):
                step(invalid)
        step(POST)
        step(POST)
        card = Board("M", self.path.read_text()).cards["M-1218-1"]
        self.assertEqual(POSTED, card.stage)
        self.assertEqual(4, card.text.count("  - Handoff:"))
        self.assertIn(IDEA["source"], card.text)

    def test_blocked_night_and_inline_references(self):
        page = self.cli("status")["pages"]["M"]
        self.assertEqual(["M-1207-1"], page["blocked"])
        self.assertEqual(["M-1215-B"], page["review_design"])
        self.assertEqual(2, sum(page["counts"].values()))
        with self.assertRaises(ValueError):
            self.cli(f"move M-1207-1 {POST} --apply")

    def test_replaying_interrupted_rejection_repairs_one_lesson(self):
        self.add(IDEA)
        command = "move M-1218-1 reject --reason կրկնություն --confirmed --apply"
        original = self.lessons.read_text()
        self.cli(command)
        self.lessons.write_text(original)
        self.assertTrue(self.cli(command)["lesson_added"])
        self.assertFalse(self.cli(command)["lesson_added"])
        self.assertEqual(1, self.lessons.read_text().count("M-1218-1 · կրկնություն"))

    def test_calendar_and_real_radar_signals_only(self):
        report = self.cli("status")
        self.assertTrue(report["analytics_recorded"])
        self.assertTrue(report["radar"]["refresh_web"])
        self.assertEqual(date(2026, 12, 18), report["last_ideas_date"])
        monday = self.cli("status --date 2027-01-04")
        self.assertFalse(monday["analytics_recorded"])
        self.assertIn("A-20270104-1", monday["pages"]["A"]["missing_last_scheduled"])
        path = self.root / "memory/trends-radar.md"
        path.parent.mkdir()
        line = "- **[2026-12-20]** signal ([source](https://example.org/))\n"
        path.write_text("## Archive\n" + line + "## Rising\n" + line.replace("12-20", "12-21")
                        + line.replace("12-20", "12-17") + "- **[2026-12-20]** no source\n")
        self.assertTrue(self.cli("status")["radar"]["refresh_web"])
        path.write_text(path.read_text() + line)
        radar = self.cli("status")["radar"]
        self.assertFalse(radar["refresh_web"])
        self.assertEqual(2, radar["recent_14d"])

    def test_reject_into_terminal_header_without_newline(self):
        self.add(IDEA)
        self.path.write_text(self.path.read_text() + "## Մերժված")
        self.cli("move M-1218-1 reject --reason կրկնություն --confirmed --apply")
        cards = Board("M", self.path.read_text()).cards
        self.assertEqual(3, len(cards))
        self.assertEqual("Մերժված", cards["M-1218-1"].stage)

    def test_legacy_keyword_and_structured_keyword_are_bound_to_card(self):
        self.add(dict(IDEA, why="Peer keyword «ԱՅԼ»"))
        self.assertEqual("ՍՑԵՆԱՐ", Board("M", self.path.read_text()).cards["M-1218-1"].keyword)
        text = self.path.read_text().replace("  - Keyword: ՍՑԵՆԱՐ\n", "")
        self.path.write_text(text.replace("CTA: keyword", "CTA: keyword «ԱՆԿՅՈՒՆ»"))
        self.cli("move M-1218-1 approve --confirmed --apply")
        with self.assertRaisesRegex(ValueError, "Keyword disagrees"):
            self.cli("move M-1218-1 script --ref v1 --keyword ՍՑԵՆԱՐ --apply")

    def test_invalid_signal_or_nonpublic_source(self):
        path = self.root / "memory/trends-radar.md"
        path.parent.mkdir()
        path.write_text("## Rising\n- **[2026-12-20]** bad ([source](https://))\n"
                        "- **[2026-12-32]** future ([source](https://example.org/))\n")
        self.assertTrue(self.cli("status")["radar"]["refresh_web"])
        for source in ("https://:example@example.org/", "https://a b/", "https://example.org/#id"):
            with self.assertRaises(ValueError):
                self.add(dict(IDEA, source=source))
