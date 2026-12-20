import json
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from unittest.mock import patch

import sources


class SourceTests(unittest.TestCase):
    key = "2026-12-18:M:peers"
    both = "--apify-usd 0.30 --firecrawl-credits 8 --cost 4"

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.usage = Path(tmp.name) / "ig" / "usage"
        self.path = self.usage / "2026-12.json"

    def cli(self, command):
        return sources.run(command.split(), self.usage)

    def test_only_claim_authorizes_and_retries_are_safe(self):
        self.assertEqual(self.cli(f"plan {self.key} {self.both}")["action"], "eligible")
        self.assertFalse(self.usage.exists())
        with ThreadPoolExecutor(4) as pool:
            calls = list(pool.map(self.cli, [f"claim {self.key} {self.both}"] * 4))
        self.assertCountEqual([c["action"] for c in calls], ["call", "hold", "hold", "hold"])
        self.assertEqual(calls[0]["cap"], "0.15")
        self.assertEqual(self.cli(f"claim {self.key} --firecrawl-credits 8 --cost 4")["action"], "hold")
        self.assertEqual(json.loads(self.path.read_text())[self.key], {
            "apify": {"cap": "0.15", "spent": None, "status": "pending"}})
        finish = f"finish {self.key} apify ok 0.0045"
        self.assertEqual(self.cli(finish), self.cli(finish))
        self.assertEqual(self.cli(f"claim {self.key} {self.both}")["action"], "reuse")
        with self.assertRaises(ValueError):
            self.cli(f"finish {self.key} apify failed 0")

    def test_exhaustion_and_known_free_credits_only(self):
        for flags in ("", "--apify-usd 0.149", "--firecrawl-credits 3 --cost 4", "--firecrawl-credits 10"):
            self.assertEqual(self.cli(f"claim {self.key} {flags}")["action"], "free")
        self.assertFalse(self.path.exists())
        self.cli(f"claim {self.key} {self.both}")
        self.cli(f"finish {self.key} apify exhausted 0")
        self.assertEqual(self.cli(f"claim {self.key} {self.both}")["provider"], "firecrawl")
        self.cli(f"finish {self.key} firecrawl exhausted 0")
        self.assertEqual(self.cli(f"claim {self.key} {self.both}")["action"], "free")
        self.assertEqual(self.cli(f"plan 2026-12-18:A:posts {self.both}")["action"], "free")
        self.assertEqual(self.cli(f"plan 2026-12-20:A:posts {self.both}")["provider"], "firecrawl")
        self.assertEqual(self.cli(f"plan 2027-01-01:A:posts {self.both}")["provider"], "apify")

    def test_pending_reserves_and_failures_still_cost(self):
        self.cli(f"claim {self.key} --apify-usd 0.15")
        next_job = "2026-12-18:A:posts"
        self.assertEqual(self.cli(f"claim {next_job} --apify-usd 0.24")["action"], "free")
        self.cli(f"finish {self.key} apify failed 0.02")
        self.assertEqual(self.cli(f"claim {self.key} {self.both}")["provider"], "firecrawl")
        self.assertEqual(self.cli(f"claim {next_job} --firecrawl-credits 5 --cost 2")["action"], "free")
        self.assertEqual(self.cli(f"claim {next_job} --apify-usd 0.10")["cap"], "0.10")

    def test_monthly_free_tier_includes_charges_and_reservations(self):
        for i in range(33):
            key = f"2026-12-{1 + i // 2:02d}:{'MA'[i % 2]}:peers"
            self.assertEqual(self.cli(f"claim {key} --apify-usd 5")["action"], "call")
            if i < 32:
                self.cli(f"finish {key} apify failed 0.15")
        self.assertEqual(self.cli("claim 2026-12-18:M:comments --apify-usd 5")["action"], "free")
        self.assertEqual(self.cli(f"claim {self.key} {self.both}")["provider"], "firecrawl")

    def test_invalid_input_damage_and_failed_writes_fail_closed(self):
        for command in ("claim 2026-12-32:M:peers", "claim 2026-12-18:private:comments",
                        f"claim {self.key} --apify-usd NaN", f"finish {self.key} apify ok 0"):
            with self.assertRaises(ValueError):
                self.cli(command)
        self.cli(f"claim {self.key} {self.both}")
        prior = self.path.read_bytes()
        with patch("sources.os.replace", side_effect=OSError("disk full")), self.assertRaises(OSError):
            self.cli(f"finish {self.key} apify ok 0")
        self.assertEqual(self.path.read_bytes(), prior)
        self.path.write_text('{"2026-12-18:M:peers":{}}')
        with self.assertRaises(ValueError):
            self.cli(f"claim {self.key} {self.both}")


if __name__ == "__main__":
    unittest.main()
