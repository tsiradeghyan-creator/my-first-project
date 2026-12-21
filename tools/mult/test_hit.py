import copy, json, subprocess, tempfile, unittest
from pathlib import Path
import hit

READER = {"human": True, "on_project": False, "knows_series": False, "saw_without_sound": True,
          "retold": True, "named_both_outcomes": True, "would_send_to": "my sister"}
IDEA = {"track": "world", "want": "wants the last biscuit", "choice": "takes it or shares it",
        "outcome_a": "eats alone, room goes dark", "outcome_b": "shares, gets the cake",
        "price": "loses the biscuit", "send_to": "a sister to a brother: this is you",
        "readers": [READER] * 6}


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
        cls.card = {"sha256": cls.ok["sha256"], "author": "Author", "objections": [],
                    "watched": {"by": "Viewer", "muted": True, "with_sound": True, "saw": [
                        {"sec": 0, "what": "colour bars slide in"}, {"sec": 2, "what": "the square crosses"},
                        {"sec": 3.5, "what": "counter reaches the end"}]}}

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def stops(self, media=None, **change):
        card = copy.deepcopy(self.card)
        card.update(change)
        return " | ".join(hit.release(card, media or self.ok))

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

    def test_objection_blocks_until_answered(self):
        o = {"text": "the vote decides nothing", "status": "open"}
        self.assertIn("OPEN", self.stops(objections=[o]))
        self.assertIn("without answer", self.stops(objections=[{**o, "status": "fixed"}]))
        done = {**o, "status": "rejected", "answer": "the short cut ends before it", "decided_by": "Lead"}
        self.assertEqual(self.stops(objections=[done]), "")
        with self.assertRaises(hit.BadInput):
            self.stops(objections=None)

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
        a = {"screen": "insights", "age_hours": 24, "reach": 1000, "shares": 20}
        self.assertIn("NOT COMPARABLE", hit.measure(a, {**a, "age_hours": 53})["notes"][0])
        self.assertIn("fell", hit.measure({**a, "shares": 10}, a)["notes"][0])

    def test_reach(self):
        self.assertEqual(hit.reach(1000, 200, 100, 1000)["share_of_market"], 0.5)

    def test_templates_are_not_accepted_empty(self):
        t = Path(hit.__file__).parent / "templates"
        self.assertTrue(hit.idea(json.loads((t / "idea.json").read_text())))
        self.assertTrue(hit.release(json.loads((t / "release.json").read_text()), self.ok))


if __name__ == "__main__":
    unittest.main()
