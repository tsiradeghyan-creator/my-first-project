"""Offline analysis of one snapshot. Run from the repository root:

python3 tools/ig/metrics.py snapshot.json --as-of 2026-12-18

Input is a JSON array, for example:
[{"source":"scrapecreators","endpoint":"user-reels","account":"ac2.film",
  "format":"reel","shortcode":"Ab_123","date":"2026-12-17",
  "plays":2150,"likes":100,"comments":null}]

Use Yerevan calendar dates, a shortcode or Instagram permalink, and integer
counts (unknown = null or omitted). Supply the latest 30 own posts or latest
peer reels. Medians use the whole comparable sample, including the candidate.
Windows include the as-of day. Ratios require at least three measured values.
"""

import argparse
from collections import defaultdict
from datetime import date
import json
from pathlib import Path
import re
from statistics import median
from urllib.parse import urlsplit


OWN = {"maghakianscripts", "ani_maghaqia"}
KEYS = ("source", "endpoint", "account", "format")
METRICS = ("plays", "likes", "comments")


def parse_day(value):
    if not isinstance(value, str) or not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value):
        raise ValueError("expected YYYY-MM-DD")
    return date.fromisoformat(value)


def normalize(row, as_of):
    if not isinstance(row, dict) or any(not isinstance(row.get(k), str) for k in KEYS):
        raise ValueError("expected source, endpoint, account and format strings")
    source, endpoint, account, kind = (row[k].strip() for k in KEYS)
    if not all(re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_./-]*", s) for s in (source, endpoint)):
        raise ValueError("use source and endpoint identifiers without URL parameters")
    account = account.removeprefix("@").lower()
    if not re.fullmatch(r"[a-z0-9_.]{1,30}", account):
        raise ValueError("invalid account handle")
    if kind not in {"reel", "carousel", "photo"}:
        raise ValueError("expected reel, carousel or photo")
    if parse_day(row.get("date")) > as_of:
        raise ValueError("post is after the as-of date")

    code = row.get("shortcode")
    if "permalink" in row:
        if not isinstance(row["permalink"], str):
            raise ValueError("invalid permalink")
        url = urlsplit(row["permalink"])
        match = re.fullmatch(r"/(?:p|reels?|tv)/([A-Za-z0-9_-]+)/?", url.path)
        if (url.scheme != "https" or url.netloc.lower() not in
                {"www.instagram.com", "instagram.com", "m.instagram.com"} or not match):
            raise ValueError("expected a canonical Instagram permalink")
        if code is not None and code != match[1]:
            raise ValueError("shortcode and permalink disagree")
        code = match[1]
    if not isinstance(code, str) or not re.fullmatch(r"[A-Za-z0-9_-]+", code):
        raise ValueError("missing or invalid shortcode")
    post = {"shortcode": code, "date": row["date"]}
    for key in METRICS:
        value = row.get(key)
        if value is not None and (type(value) is not int or value < 0):
            raise ValueError(f"{key} must be a non-negative integer or null")
        post[key] = value
    return (source, endpoint, account, kind), post


def summarize(key, posts, as_of, warnings):
    own = key[2] in OWN
    label = " / ".join(key)
    counts, medians = {}, {}
    for metric in METRICS:
        values = [p[metric] for p in posts if p[metric] is not None]
        counts[metric] = len(values)
        medians[metric] = median(values) if values else None
        if metric == "plays" and key[3] != "reel" and not values:
            continue
        if len(values) != len(posts):
            warnings.append(f"{label}: {len(posts) - len(values)} unknown {metric}")
        if len(values) < 3 or not medians[metric]:
            warnings.append(f"{label}: insufficient sample or zero median for {metric} ratios")

    recent, outliers = [], []
    for post in sorted(posts, key=lambda p: (p["date"], p["shortcode"]), reverse=True):
        age = (as_of - parse_day(post["date"])).days
        ratios = {
            k: round(post[k] / medians[k], 4)
            if counts[k] >= 3 and medians[k] and post[k] is not None else None
            for k in METRICS
        }
        response = (round(post["comments"] / post["likes"], 4)
                    if post["likes"] and post["comments"] is not None else None)
        item = dict(post, ratios=ratios, comments_per_like=response)
        if own and age < 7:
            recent.append(item)
        elif (not own and key[3] == "reel" and age < 21 and ratios["plays"] is not None
              and post["plays"] >= 2 * medians["plays"]):
            outliers.append(item)
    return dict(zip(KEYS, key), posts=len(posts), counts=counts, medians=medians,
                recent=recent, outliers=outliers)


def analyze(rows, as_of):
    if not isinstance(rows, list):
        raise ValueError("expected a JSON array of posts")
    warnings = [] if rows else ["No observations. Metrics are unknown."]
    grouped, seen = defaultdict(list), {}
    for i, row in enumerate(rows, 1):
        try:
            key, post = normalize(row, as_of)
        except ValueError as error:
            raise ValueError(f"row {i}: {error}") from error
        identity = (*key[:3], post["shortcode"])
        if identity in seen:
            if seen[identity] != (key, post):
                raise ValueError(f"row {i}: conflicting duplicate, supply a single snapshot")
            warnings.append(f"row {i}: duplicate skipped")
            continue
        seen[identity] = (key, post)
        grouped[key].append(post)
    groups = [summarize(k, grouped[k], as_of, warnings) for k in sorted(grouped)]
    return {"as_of": as_of.isoformat(), "groups": groups, "warnings": warnings}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("--as-of", required=True, type=parse_day)
    args = parser.parse_args()
    try:
        report = analyze(json.loads(args.snapshot.read_text(encoding="utf-8")), args.as_of)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(report, ensure_ascii=False, indent=2))
