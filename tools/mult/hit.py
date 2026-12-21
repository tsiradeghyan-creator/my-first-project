#!/usr/bin/env python3
"""Decision gates for short cartoons. Standard library + ffmpeg. Offline.

  hit.py reach   --target 1000000 --views 35783 --reach 19997 --market 1834400
  hit.py idea    idea.json
  hit.py release release.json FINAL.mp4
  hit.py measure now.json [baseline.json]

Exit code 0 = go, 1 = stop, 2 = broken input. Templates: tools/mult/templates/.
A pass means "worth publishing / worth making", never "will get a million".
"""
import argparse
import hashlib
import json
import math
import re
import subprocess
import sys
from pathlib import Path

CLOSED = {"fixed", "rejected"}
RATES = ("shares", "comments", "saves", "follows")


class BadInput(Exception):
    pass


def load(path):
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        raise BadInput(f"{path}: {e}")
    if not isinstance(data, dict):
        raise BadInput(f"{path}: expected a JSON object")
    return data


def number(value, name, minimum=0):
    if (isinstance(value, bool) or not isinstance(value, (int, float))
            or not math.isfinite(value) or value < minimum):
        raise BadInput(f"{name}: expected a number >= {minimum}, got {value!r}")
    return value


def text(value, least=1):
    return isinstance(value, str) and len(value.strip()) >= least


# ---------- reach: is the target possible in this market? ----------
def reach(target, views, reached, market):
    per_viewer = number(views, "views", 1) / number(reached, "reach", 1)
    viewers = number(target, "target", 1) / per_viewer
    return {"views_per_viewer": round(per_viewer, 2), "viewers_needed": round(viewers),
            "share_of_market": round(viewers / number(market, "market", 1), 3)}


# ---------- idea: blind readers, before any paid generation ----------
def idea(card):
    stop = []
    for key in ("want", "choice", "outcome_a", "outcome_b", "price", "send_to"):
        if not text(card.get(key), 8):
            stop.append(f"{key}: not written")
    if text(card.get("outcome_a")) and card.get("outcome_a") == card.get("outcome_b"):
        stop.append("both outcomes are the same: there is no choice")
    if card.get("track") not in ("local", "world"):
        stop.append("track: choose local or world")
    everyone = card.get("readers", [])
    if not isinstance(everyone, list) or any(not isinstance(r, dict) for r in everyone):
        raise BadInput("readers: expected a list of objects")
    readers = [r for r in everyone if r.get("human") is True and r.get("on_project") is False]
    if card.get("track") == "world":
        readers = [r for r in readers if r.get("knows_series") is False
                   and r.get("saw_without_sound") is True]
    if len(readers) < 6:
        stop.append(f"valid blind human readers: {len(readers)} of 6")
        return stop
    need = math.ceil(len(readers) * 2 / 3)
    for key, label in (("retold", "retold the story correctly"),
                       ("named_both_outcomes", "named both outcomes")):
        got = sum(r.get(key) is True for r in readers)
        if got < need:
            stop.append(f"{label}: {got} of {len(readers)}, need {need}")
    # A sender must name a person; politeness ("nice, I'd share it") does not count.
    senders = sum(text(r.get("would_send_to"), 2) for r in readers)
    if senders < math.ceil(len(readers) / 3):
        stop.append(f"named someone to send it to: {senders} of {len(readers)}, "
                    f"need {math.ceil(len(readers) / 3)}")
    return stop


# ---------- release: the exact file that goes out ----------
def run(args):
    try:
        return subprocess.run(args, capture_output=True, text=True, timeout=600)
    except (OSError, subprocess.TimeoutExpired) as e:
        raise BadInput(str(e))


def inspect(path):
    path = Path(path).resolve()
    if not path.is_file():
        raise BadInput(f"{path}: no such file")
    p = run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(path)])
    if p.returncode:
        raise BadInput(f"not a readable video: {p.stderr.strip()}")
    info = json.loads(p.stdout)
    video = [s for s in info["streams"] if s["codec_type"] == "video"]
    audio = any(s["codec_type"] == "audio" for s in info["streams"])
    if not video:
        raise BadInput("no video stream")
    args = ["ffmpeg", "-hide_banner", "-nostats", "-i", str(path),
            "-vf", "blackdetect=d=0.5:pix_th=0.10,freezedetect=n=-60dB:d=2"]
    args += ["-af", "silencedetect=n=-50dB:d=2,volumedetect"] if audio else []
    p = run(args + ["-f", "null", "-"])
    if p.returncode:
        raise BadInput(f"video does not decode: {p.stderr[-300:]}")
    log = p.stderr
    duration = float(info["format"]["duration"])
    freezes = sum(map(float, re.findall(r"freeze_duration: ([\d.]+)", log)))
    starts = re.findall(r"freeze_start: ([\d.]+)", log)
    if len(starts) > len(re.findall(r"freeze_end", log)):
        freezes += duration - float(starts[-1])
    peak = re.search(r"max_volume: (-?[\d.]+|-inf) dB", log)
    return {"sha256": hashlib.sha256(path.read_bytes()).hexdigest(), "duration": round(duration, 3),
            "width": video[0]["width"], "height": video[0]["height"], "audio": audio,
            "black": round(sum(map(float, re.findall(r"black_duration:([\d.]+)", log))), 2),
            "frozen": round(freezes, 2),
            "peak_db": float(peak[1]) if peak else None}


def release(card, media):
    stop, dur = [], media["duration"]
    if card.get("sha256") != media["sha256"]:
        stop.append("review belongs to another file (sha256 differs): watch THIS file")
    if media["height"] <= media["width"]:
        stop.append(f"not vertical: {media['width']}x{media['height']}")
    if media["black"] > dur * 0.2:
        stop.append(f"black picture {media['black']} s of {dur} s")
    if media["frozen"] > dur * 0.5:
        stop.append(f"frozen picture {media['frozen']} s of {dur} s")
    if not media["audio"] or media["peak_db"] is None or media["peak_db"] < -50:
        stop.append("no audible sound")

    if not text(card.get("author")):
        stop.append("author: not written")
    watched = card.get("watched", {})
    if not isinstance(watched, dict):
        raise BadInput("watched: expected an object")
    who = watched.get("by")
    if not text(who, 2):
        stop.append("watched.by: a person's name is required")
    elif text(card.get("author")) and who.strip().casefold() == card["author"].strip().casefold():
        stop.append("the author cannot approve their own cut")
    for key in ("muted", "with_sound"):
        if watched.get(key) is not True:
            stop.append(f"watched.{key}: not done")
    notes = watched.get("saw", [])
    if not isinstance(notes, list) or any(not isinstance(n, dict) for n in notes):
        raise BadInput("watched.saw: expected a list of objects")
    good = {}
    for n in notes:
        if text(n.get("what"), 12) and 0 <= number(n.get("sec"), "saw.sec") <= dur:
            good[n["what"].strip().casefold()] = n["sec"]
    secs = list(good.values())
    if len(good) < 3 or max(secs) - min(secs) < dur * 0.5:
        stop.append("write 3 different things seen, spread over at least half of the video")

    objections = card.get("objections")
    if not isinstance(objections, list) or any(not isinstance(o, dict) for o in objections):
        raise BadInput("objections: expected a list (empty if nobody objected)")
    for o in objections:
        state = o.get("status")
        if state not in CLOSED:
            stop.append(f"OPEN objection: {o.get('text', '?')!r}")
        elif not text(o.get("answer"), 12) or not text(o.get("decided_by"), 2):
            stop.append(f"objection closed without answer or name: {o.get('text', '?')!r}")
    return stop


# ---------- measure: what to change next ----------
def biggest_drop(curve):
    """Steepest loss per second between NEIGHBOURING seconds; gaps are reported, not guessed."""
    try:
        points = sorted((int(k), number(v, f"retention[{k}]")) for k, v in curve.items()
                        if v is not None)
    except (ValueError, AttributeError):
        raise BadInput('retention: expected {"0": 100, "1": 87.1, ...}')
    drops, gaps = [], []
    for (a, x), (b, y) in zip(points, points[1:]):
        (drops if b - a == 1 else gaps).append((round(x - y, 1), a, b))
    return max(drops, default=None), max(gaps, default=None)


def measure(now, base=None):
    viewers = number(now.get("reach"), "reach", 1)
    out = {"reach": viewers, "age_hours": number(now.get("age_hours"), "age_hours")}
    for key in RATES:
        v = now.get(key)
        out[key + "_per_1000"] = None if v is None else round(number(v, key) * 1000 / viewers, 2)
    drop, gap = biggest_drop(now.get("retention") or {})
    out["steepest_known_drop"] = drop
    out["largest_unmeasured_gap"] = gap
    notes = []
    if gap and (drop is None or gap[0] > drop[0]):
        notes.append(f"UNKNOWN: {gap[0]} points were lost somewhere in {gap[1]}-{gap[2]} s; "
                     "do not name a worst second")
    if base:
        b = measure(base)
        out["baseline"] = b
        if now.get("screen") != base.get("screen") or not now.get("screen"):
            notes.append("NOT COMPARABLE: different or missing source screen")
        elif abs(out["age_hours"] - b["age_hours"]) > 3:
            notes.append("NOT COMPARABLE: ages differ by more than 3 hours")
        elif None not in (out["shares_per_1000"], b["shares_per_1000"]):
            better = out["shares_per_1000"] >= b["shares_per_1000"]
            notes.append("sends per viewer " + ("held: keep the idea type, work on the opening"
                         if better else "fell: change the idea before the opening"))
    out["notes"] = notes
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("reach")
    for name in ("target", "views", "reach", "market"):
        r.add_argument("--" + name, type=float, required=True)
    sub.add_parser("idea").add_argument("card")
    r = sub.add_parser("release")
    r.add_argument("card"), r.add_argument("video")
    r = sub.add_parser("measure")
    r.add_argument("now"), r.add_argument("baseline", nargs="?")
    a = ap.parse_args(argv)
    try:
        if a.cmd == "reach":
            print(json.dumps(reach(a.target, a.views, a.reach, a.market), indent=2))
            return 0
        if a.cmd == "measure":
            result = measure(load(a.now), load(a.baseline) if a.baseline else None)
            print(json.dumps(result, ensure_ascii=False, indent=2))
            return 0
        if a.cmd == "idea":
            stop = idea(load(a.card))
        else:
            media = inspect(a.video)
            print(json.dumps(media, indent=2))
            stop = release(load(a.card), media)
    except BadInput as e:
        print(f"BAD INPUT: {e}", file=sys.stderr)
        return 2
    for line in stop:
        print("STOP  " + line)
    print("RESULT: " + ("STOP" if stop else "GO"))
    return int(bool(stop))


if __name__ == "__main__":
    sys.exit(main())
