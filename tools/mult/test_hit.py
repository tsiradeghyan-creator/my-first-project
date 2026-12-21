import copy, json, subprocess, sys, tempfile, unittest
from pathlib import Path
import hit

READER = {"human": True, "on_project": False, "knows_series": False, "saw_without_sound": True,
          "retold": True, "named_both_outcomes": True, "would_send_to": "my sister"}
IDEA = {"track": "world", "want": "wants the last biscuit", "choice": "takes it or shares it",
        "outcome_a": "eats alone, room goes dark", "outcome_b": "shares, gets the cake",
        "price": "loses the biscuit", "send_to": "a sister to a brother: this is you",
        "readers": [READER] * 6}


ORIGINAL = {"original": True}
PROFILE = {"id": "station", "approver": "Lead", "characters": [
    {"name": "Գոռ", "voice": "v1", "rights": ORIGINAL}, {"name": "Սեդա", "voice": "v2", "rights": ORIGINAL}]}
PILOT = {"id": "pilot-x", "approver": "Lead", "private_terms": ["գրամեքենա", "134 սերիա"],
         "characters": [{"name": "Անի", "voice": "v9"}, {"name": "Մելս"}]}
LINES = [{"who": "Գոռ", "text": "Էլի զրո ա։", "voice": "v1"}, {"who": "Սեդա", "text": "Գրի՛ր երեկվանը։", "voice": "v2"}]


def video(path, src):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", src, "-f", "lavfi", "-i",
                    "sine=440:d=4", "-t", "4", "-pix_fmt", "yuv420p", str(path)], check=True)


class Gates(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        d = Path(cls.tmp.name)
        video(d / "ok.mp4", "testsrc2=s=180x320:r=10")
        video(d / "black.mp4", "color=black:s=180x320:r=10")
        video(d / "still.mp4", "color=red:s=180x320:r=10")
        cls.ok, cls.black, cls.still = (hit.inspect(d / f"{n}.mp4") for n in ("ok", "black", "still"))
        cls.card = {"sha256": cls.ok["sha256"], "author": "Author",
                    "watched": {"by": "Viewer", "muted": True, "with_sound": True, "saw": [
                        {"sec": 0, "what": "colour bars slide in"}, {"sec": 2, "what": "the square crosses"},
                        {"sec": 3.5, "what": "counter reaches the end"}]}}

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def setUp(self):
        self.box = tempfile.TemporaryDirectory()
        self.addCleanup(self.box.cleanup)
        self.dir = Path(self.box.name)
        self.log = self.dir / "log.jsonl"

    def put(self, name, value):
        p = self.dir / name
        p.write_text(value if isinstance(value, str) else json.dumps(value, ensure_ascii=False), encoding="utf-8")
        return p

    def stops(self, media=None, **change):
        card = copy.deepcopy(self.card)
        card.update(change)
        return " | ".join(hit.release(PROFILE, [], card, media or self.ok))

    def test_good_file_passes(self):
        self.assertEqual(self.stops(), "")

    def test_black_and_still_stop_even_with_perfect_paperwork(self):
        self.assertIn("black", self.stops(self.black, sha256=self.black["sha256"]))
        self.assertIn("frozen", self.stops(self.still, sha256=self.still["sha256"]))

    def test_review_of_old_cut_is_void(self):
        self.assertIn("another file", self.stops(sha256="0" * 64))

    def test_filler_evidence_and_self_review(self):
        w = {"by": "author ", "muted": True, "with_sound": True, "saw": [{"sec": i, "what": "x"} for i in range(3)]}
        s = self.stops(watched=w)
        self.assertIn("their own", s)
        self.assertIn("3 different", s)

    def gate(self, script):
        return " | ".join(hit.script_gate(PROFILE, hit.read_log(self.log), script, "Writer"))

    def test_objection_survives_edits_until_answered_and_reread(self):
        v1 = self.put("v1.json", {"count": 2, "lines": LINES})
        self.assertIn("nobody except the author", self.gate(v1))
        hit.add_read(self.log, v1, "script", "Reader", "FAIL", "the vote decides nothing")
        self.assertIn("OPEN", self.gate(v1))
        v2 = self.put("v2.json", {"count": 3, "lines": LINES + LINES[:1]})
        self.assertIn("OPEN", self.gate(v2))
        self.assertIn("OPEN", " ".join(hit.release(PROFILE, hit.read_log(self.log), self.card, self.ok)))
        with self.assertRaises(hit.BadInput):
            hit.add_answer(self.log, 1, v1, "fixed", "Writer", "changed the ending")
        hit.add_answer(self.log, 1, v2, "fixed", "Writer", "changed the ending")
        hit.add_read(self.log, v2, "script", "Writer", "PASS", "I like my own script")
        self.assertIn("nobody else has read", self.gate(v2))
        hit.add_read(self.log, v2, "script", "Reader", "PASS", "now the choice matters")
        self.assertEqual(self.gate(v2), "")

    def test_only_the_approver_rejects(self):
        v1 = self.put("v1.json", {"count": 2, "lines": LINES})
        hit.add_read(self.log, v1, "script", "Reader", "FAIL", "the vote decides nothing")
        hit.add_answer(self.log, 1, v1, "rejected", "Writer", "I do not agree with it")
        self.assertIn("only Lead", self.gate(v1))
        hit.add_answer(self.log, 1, v1, "rejected", "Lead", "the vote is a joke, keep it")
        self.assertEqual(self.gate(v1), "")

    def test_removed_log_line_is_noticed(self):
        v1 = self.put("v1.json", {"count": 2, "lines": LINES})
        for verdict in ("FAIL", "PASS"):
            hit.add_read(self.log, v1, "script", "Reader", verdict, "the vote decides nothing")
        self.log.write_text(self.log.read_text().splitlines()[1] + "\n")
        with self.assertRaises(hit.BadInput):
            hit.read_log(self.log)

    def test_swapped_speakers_and_voices(self):
        self.assertEqual(hit.speech(PROFILE, LINES, LINES), [])
        swapped = [{**LINES[0], "who": "Սեդա"}, {**LINES[1], "who": "Գոռ"}]
        self.assertEqual(len(hit.speech(PROFILE, LINES, swapped)), 2)
        voices = [{**LINES[0], "voice": "v2"}, LINES[1]]
        self.assertEqual(len(hit.speech(PROFILE, LINES, voices)), 1)
        self.assertTrue(hit.speech(PROFILE, LINES, LINES[:1]))

    def test_silent_story_is_allowed_but_not_called_a_pass(self):
        silent = [{"who": "", "text": "", "action": "the keeper stops and listens"}] * 3
        self.assertEqual(hit.spoken(PROFILE, silent), [])
        self.assertTrue(hit.spoken(PROFILE, [{"text": ""}]))
        self.assertIn("words differ", hit.speech(PROFILE, silent[:1], LINES[:1])[0])
        f, pr = self.put("q.json", {"count": 3, "lines": silent}), self.put("p.json", PROFILE)
        r = subprocess.run([sys.executable, hit.__file__, "speech", pr, f, f], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0)
        self.assertIn("N/A", r.stdout)
        self.assertNotIn("GO", r.stdout)

    def test_lost_beats_are_noticed(self):
        with self.assertRaises(hit.BadInput):
            hit.rows(self.put("l.json", {"count": 8, "lines": LINES}))
        with self.assertRaises(hit.BadInput):
            hit.rows(self.put("m.json", {"lines": LINES}))

    def test_hand_corrected_word_needs_an_ear(self):
        fixed = [{**LINES[0], "corrected": True}, LINES[1]]
        self.assertIn("by ear", hit.speech(PROFILE, LINES, fixed)[0])
        fixed[0]["heard_by"] = "Listener"
        self.assertEqual(hit.speech(PROFILE, LINES, fixed), [])

    def test_rights_need_a_document(self):
        self.assertEqual(len(hit.rights(PILOT)), 2)
        r = {"who": "Actor", "covers": "likeness, reels", "date": "2026-01-01", "document": "contract 4"}
        self.assertEqual(hit.rights({"characters": [{"name": "Մելս", "rights": r}]}), [])

    def test_release_stops_without_rights(self):
        self.assertIn("rights for", " ".join(hit.release(PILOT, [], self.card, self.ok)))

    def test_leak(self):
        clean = self.put("a.txt", "Գոռը մեխանիկա է սովորում։ Անիմաստ է։")
        dirty = self.put("b.txt", "x\nԱնի՞ն գրամեքենայի մոտ է, Մելսի հետ։")
        self.assertEqual(hit.leak(PROFILE, PILOT, [clean]), [])
        self.assertEqual(len(hit.leak(PROFILE, PILOT, [dirty])), 3)
        self.assertEqual(hit.leak(PILOT, PILOT, [dirty]), [])

    def test_publication_binds_reel_file_and_numbers(self):
        out = self.dir / "p.json"
        at = "2026-01-01T19:00+04:00"
        self.assertIn("another cut", hit.publish(self.ok, "ABC", 47.5, at, out)[0])
        self.assertFalse(out.exists())
        self.assertEqual(hit.publish(self.ok, "ABC", 4, at, out), [])
        with self.assertRaises(hit.BadInput):
            hit.publish(self.ok, "ABC", 4, at, out)
        rec = hit.load(out)
        now = {"reel": "ABC", "measured_at": "2026-01-02T15:00+00:00", "reach": 10}
        self.assertEqual(hit.bound(now, rec)["age_hours"], 24)
        for bad in ({"reel": "XYZ"}, {"measured_at": "2026-01-02T15:00"}, {"measured_at": "2025-01-02T15:00+00:00"}):
            with self.assertRaises(hit.BadInput):
                hit.bound({**now, **bad}, rec)

    def test_command_line_end_to_end(self):
        pr, script = self.put("profile.json", PROFILE), self.put("s.json", {"count": 2, "lines": LINES})
        card, film = self.put("r.json", self.card), Path(self.tmp.name) / "ok.mp4"
        def cli(*args):
            return subprocess.run([sys.executable, hit.__file__, *map(str, args)], capture_output=True).returncode
        self.assertEqual(cli("read", self.log, script, "--stage", "script", "--by", "Reader",
                             "--verdict", "FAIL", "--text", "the vote decides nothing"), 0)
        self.assertEqual(cli("script", pr, self.log, script, "--author", "Writer"), 1)
        self.assertEqual(cli("release", pr, self.log, card, film), 1)
        self.assertEqual(cli("answer", self.log, 1, script, "--status", "rejected", "--by", "Lead",
                             "--why", "the vote is a joke, keep it"), 0)
        self.assertEqual(cli("script", pr, self.log, script, "--author", "Writer"), 0)
        self.assertEqual(cli("speech", pr, script, script), 0)
        out = self.dir / "p.json"
        self.assertEqual(cli("publish", pr, self.log, card, film, "--reel", "ABC", "--seconds", 4,
                             "--at", "2026-01-01T19:00+04:00", "--out", out), 0)
        now = self.put("n.json", {"reel": "ABC", "measured_at": "2026-01-02T19:00+04:00", "reach": 10})
        self.assertEqual(cli("measure", now, "--published", out), 0)
        self.assertEqual(cli("leak", pr, self.put("o.json", PILOT), script), 0)

    def test_idea(self):
        self.assertEqual(hit.idea(IDEA), [])
        self.assertTrue(hit.idea({**IDEA, "outcome_b": IDEA["outcome_a"]}))
        ai = [{**READER, "human": False}] * 12
        self.assertIn("0 of 6", " ".join(hit.idea({**IDEA, "readers": ai})))
        fans = [{**READER, "knows_series": True}] * 6
        self.assertTrue(hit.idea({**IDEA, "readers": fans}))
        self.assertEqual(hit.idea({**IDEA, "track": "local", "readers": fans}), [])
        polite = [{**READER, "would_send_to": ""}] * 6
        self.assertIn("send it to", " ".join(hit.idea({**IDEA, "readers": polite})))

    def test_measure_never_names_a_drop_across_a_gap(self):
        m = hit.measure({"age_hours": 24, "reach": 1000, "shares": 20,
                         "retention": {"0": 100, "1": None, "2": 59, "3": 54}})
        self.assertEqual(m["steepest_known_drop"], (5, 2, 3))
        self.assertIn("UNKNOWN", m["notes"][0])
        self.assertEqual(m["shares_per_1000"], 20)
        self.assertIsNone(m["comments_per_1000"])

    def test_measure_refuses_different_ages(self):
        a = {"screen": "insights", "mode": "public", "age_hours": 24, "reach": 1000, "shares": 20}
        self.assertIn("NOT COMPARABLE", hit.measure(a, {**a, "age_hours": 53})["notes"][0])
        self.assertIn("fell", hit.measure({**a, "shares": 10}, a)["notes"][0])
        early = {**a, "age_hours": 3}
        self.assertIn("same age", hit.measure({**early, "age_hours": 5.5}, early)["notes"][0])
        odd = {**a, "age_hours": 50}
        self.assertIn("same age", hit.measure(odd, odd)["notes"][0])
        self.assertIn("mode", hit.measure({**a, "mode": "trial"}, a)["notes"][0])

    def test_reach(self):
        self.assertEqual(hit.reach(1000, 200, 100, 1000)["share_of_market"], 0.5)

    def test_templates_are_not_accepted_empty(self):
        t = Path(hit.__file__).parent / "templates"
        self.assertTrue(hit.idea(json.loads((t / "idea.json").read_text())))
        self.assertTrue(hit.release(PROFILE, [], json.loads((t / "release.json").read_text()), self.ok))
        self.assertTrue(hit.rights(json.loads((t / "profile.json").read_text())))


if __name__ == "__main__":
    unittest.main()
