import unittest
from datetime import date, timedelta

from metrics import analyze


DAY = date(2026, 12, 18)


def post(code, plays=100, age=0, **changes):
    row = dict(source="scrapecreators", endpoint="user-reels", account="peer",
               format="reel", shortcode=code, date=(DAY - timedelta(days=age)).isoformat(),
               plays=plays, likes=20, comments=4)
    return {**row, **changes}


class MetricsTests(unittest.TestCase):
    def test_peer_sample_window_and_exact_threshold(self):
        rows = [post(str(i), 100000, 25) for i in range(4)]
        rows += [post("old", 900000, 21), post("hit", 200000, 20), post("near", 199999)]
        group = analyze(rows, DAY)["groups"][0]
        self.assertEqual(100000, group["medians"]["plays"])
        self.assertEqual(["hit"], [p["shortcode"] for p in group["outliers"]])
        self.assertEqual(2, group["outliers"][0]["ratios"]["plays"])
        self.assertEqual(0.2, group["outliers"][0]["comments_per_like"])
        self.assertFalse(group["recent"])

    def test_own_week_and_missing_values(self):
        rows = [post("old", 0, 7), post("fresh", 10, 6, likes=0), post("today", 20, comments=None)]
        for account in ("@Ani_Maghaqia", "maghakianscripts"):
            report = analyze([dict(row, account=account) for row in rows], DAY)
            group = report["groups"][0]
            self.assertEqual(["today", "fresh"], [p["shortcode"] for p in group["recent"]])
            self.assertEqual(2, group["recent"][0]["ratios"]["plays"])
            self.assertEqual(2, group["counts"]["comments"])
            self.assertTrue(all(p["comments_per_like"] is None for p in group["recent"]))
            self.assertIsNone(group["recent"][1]["ratios"]["comments"])
            self.assertFalse(group["outliers"])
            self.assertTrue(report["warnings"])

    def test_sources_accounts_formats_and_zero_median(self):
        rows = [post("a", 100), post("b", 0), post("c", 0), post("a", source="apify"),
                post("a", endpoint="user-posts"), post("a", account="other"),
                post("d", None, format="carousel")]
        report = analyze(rows, DAY)
        self.assertEqual(5, len(report["groups"]))
        self.assertTrue(all(not g["outliers"] for g in report["groups"]))
        self.assertTrue(report["warnings"])
        self.assertTrue(analyze([], DAY)["warnings"])

    def test_deduplication_and_conflicting_observations(self):
        url_post = post("Ab_-")
        del url_post["shortcode"]
        url_post["permalink"] = "https://www.instagram.com/reel/Ab_-/?utm_source=test"
        report = analyze([post("Ab_-"), url_post, post("ab_-")], DAY)
        self.assertEqual(2, report["groups"][0]["posts"])
        self.assertIn("duplicate", report["warnings"][0])
        for duplicate in (post("Ab_-", 321), post("Ab_-", format="photo")):
            with self.assertRaisesRegex(ValueError, "conflicting duplicate"):
                analyze([url_post, duplicate], DAY)

    def test_invalid_records(self):
        for row in (None, post("a", True), post("a", -1), post("a", age=-1),
                    post("a", date="2026-02-30"), post("a", account=""), post(""),
                    post("a", permalink="https://instagram.com/p/b/"),
                    post("a", permalink="https://instagram.com.example.com/p/a/")):
            with self.subTest(row=row), self.assertRaisesRegex(ValueError, "row 1"):
                analyze([row], DAY)
