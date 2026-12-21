#!/usr/bin/env python3
"""Decision gates for short cartoons. Standard library + ffmpeg. Offline.

  hit.py reach   --target 1000000 --views 35783 --reach 19997 --market 1834400
  hit.py idea    idea.json
  hit.py read    log.jsonl FILE --stage script --by NAME --verdict FAIL --text "..."
  hit.py answer  log.jsonl NUMBER FILE --status fixed|rejected --by NAME --why "..."
  hit.py script  profile.json log.jsonl script.json --author NAME
  hit.py speech  profile.json script.json edit.json
  hit.py release profile.json log.jsonl release.json FINAL.mp4
  hit.py publish profile.json log.jsonl release.json FINAL.mp4 --reel ID --seconds 16.4 --at 2026-01-31T19:24+04:00 --out published.json
  hit.py measure now.json [baseline.json] [--published published.json]
  hit.py leak    own-profile.json other-profile.json FILE...

Exit code 0 = go, 1 = stop, 2 = broken input. Templates: tools/mult/templates/.
The log is append-only: an objection stays until a named person answers it.
Keep the log in git; git is what shows a deleted last line.
A pass means "worth publishing / worth making", never "will get a million".
"""
import argparse
import hashlib
import json
import math
import re
import subprocess
import sys
import unicodedata
from datetime import datetime
from pathlib import Path

WINDOWS = ((3, 0.5), (4.5, 0.25), (24, 3), (72, 6), (168, 12))  # hours after publication, tolerance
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


def same(a, b):
    return text(a) and text(b) and a.strip().casefold() == b.strip().casefold()


def digest(path):
    try:
        return hashlib.sha256(Path(path).read_bytes()).hexdigest()
    except OSError as e:
        raise BadInput(str(e))


def rows(path, key="lines"):
    data = load(path)
    found = data.get(key)
    if not isinstance(found, list) or not found or any(not isinstance(r, dict) for r in found):
        raise BadInput(f"{path}: {key} must be a non-empty list of objects")
    # count is taken from the human-readable script, so an import that drops beats is caught
    if data.get("count") != len(found):
        raise BadInput(f"{path}: count says {data.get('count')} beats, {len(found)} were read")
    return found


# ---------- profile: what belongs to this project only ----------
def characters(profile):
    people = profile.get("characters")
    if (not isinstance(people, list) or not people
            or any(not isinstance(c, dict) or not text(c.get("name")) for c in people)):
        raise BadInput("profile.characters: expected a list of objects with a name")
    return people


def rights(profile):
    """Every character needs a written, dated agreement or must be marked original."""
    stop = []
    for c in characters(profile):
        r = c.get("rights")
        r = r if isinstance(r, dict) else {}
        if r.get("original") is True:
            continue
        if not all(text(r.get(k), 2) for k in ("who", "covers", "date", "document")):
            stop.append(f"rights for {c['name']}: write who agreed, what it covers, date and document")
    return stop


# ---------- log: objections that cannot quietly disappear ----------
def read_log(path):
    path = Path(path)
    if not path.exists():
        return []
    try:
        log = [json.loads(x) for x in path.read_text(encoding="utf-8").splitlines() if x.strip()]
    except (OSError, ValueError) as e:
        raise BadInput(f"{path}: {e}")
    if any(not isinstance(e, dict) for e in log):
        raise BadInput(f"{path}: expected one object per line")
    if [e.get("n") for e in log] != list(range(1, len(log) + 1)):
        raise BadInput(f"{path}: a line is missing or renumbered; restore the log from git")
    return log


def add_log(path, entry):
    entry = {"n": len(read_log(path)) + 1, **entry}
    with open(path, "a", encoding="utf-8") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")
    return entry


def add_read(path, file, stage, by, verdict, words):
    if not text(by, 2) or not text(words, 12):
        raise BadInput("a reading needs a reader's name and at least 12 characters of reason")
    return add_log(path, {"type": "read", "stage": stage, "sha256": digest(file), "by": by,
                          "verdict": verdict, "text": words})


def add_answer(path, number_, file, status, by, why):
    log = read_log(path)
    if not 1 <= number_ <= len(log) or log[number_ - 1].get("verdict") != "FAIL":
        raise BadInput(f"entry {number_} is not a FAIL")
    if not text(by, 2) or not text(why, 12):
        raise BadInput("an answer needs a name and at least 12 characters of reason")
    sha = digest(file)
    if status == "fixed" and sha == log[number_ - 1]["sha256"]:
        raise BadInput("'fixed' but the file has not changed")
    return add_log(path, {"type": "answer", "to": number_, "status": status, "sha256": sha,
                          "by": by, "why": why})


def unsettled(log, approver):
    """A rejection is the approver's decision; a fix also needs a later PASS on a changed file."""
    stop = []
    for fail in log:
        if fail.get("type") != "read" or fail.get("verdict") != "FAIL":
            continue
        answers = [a for a in log if a.get("type") == "answer" and a.get("to") == fail["n"]]
        last = answers[-1] if answers else {}
        label = f"objection {fail['n']} by {fail.get('by')}: {fail.get('text')!r}"
        if last.get("status") == "rejected":
            if not same(last.get("by"), approver):
                stop.append(f"{label}: only {approver} may reject it")
        elif last.get("status") == "fixed":
            if not any(r.get("type") == "read" and r.get("verdict") == "PASS"
                       and r["n"] > last["n"] and r.get("stage") == fail.get("stage")
                       and r.get("sha256") != fail["sha256"]
                       and not same(r.get("by"), last.get("by")) for r in log):
                stop.append(f"{label}: fixed, but nobody else has read the new version")
        else:
            stop.append(f"OPEN {label}")
    return stop


def approver_of(profile):
    if not text(profile.get("approver"), 2):
        raise BadInput("profile.approver: write the person who has the last word")
    return profile["approver"]


def script_gate(profile, log, file, author):
    stop = unsettled(log, approver_of(profile))
    sha = digest(file)
    if not any(e.get("type") == "read" and e.get("stage") == "script" and e.get("sha256") == sha
               and not same(e.get("by"), author) for e in log):
        stop.append("nobody except the author has read THIS version of the script")
    return stop + spoken(profile, rows(file))


# ---------- speech: right words from the right mouth ----------
# Compares what the edit list says. It does not listen: who is really heard needs a human ear.
def plain(value):
    value = unicodedata.normalize("NFC", str(value or "")).casefold()
    return " ".join(re.sub(r"[^\w\s]", "", value).split())


def spoken(profile, script):
    """A silent beat is fine when its action is written; an empty one is a lost line."""
    names = {c["name"] for c in characters(profile)}
    stop = []
    for i, r in enumerate(script, 1):
        if plain(r.get("text")):
            if r.get("who") not in names:
                stop.append(f"line {i}: speaker {r.get('who')!r} is not in the profile")
        elif not text(r.get("action"), 8):
            stop.append(f"line {i}: no words and no action")
    return stop


def speech(profile, script, edit):
    voices = {c["name"]: c.get("voice") for c in characters(profile)}
    stop = spoken(profile, script)
    if len(script) != len(edit):
        stop.append(f"script has {len(script)} lines, edit has {len(edit)}")
    for i, (a, b) in enumerate(zip(script, edit), 1):
        if plain(a.get("text")) != plain(b.get("text")):
            stop.append(f"line {i}: words differ")
        if b.get("corrected") is True and not text(b.get("heard_by"), 2):
            stop.append(f"line {i}: transcript corrected by hand, nobody has confirmed it by ear")
        if not plain(a.get("text")):
            continue
        if a.get("who") != b.get("who"):
            stop.append(f"line {i}: {a.get('who')} should speak, {b.get('who')} does")
        want = voices.get(a.get("who"))
        if not text(want):
            stop.append(f"line {i}: no voice in the profile for {a.get('who')}")
        elif b.get("voice") != want:
            stop.append(f"line {i}: voice {b.get('voice')!r}, {a.get('who')} has {want!r}")
    return stop


# ---------- leak: nothing of project A inside project B ----------
ENDINGS = "(?:ներ|եր)?յ?(?:ից|ով|ում|ին|իս|իդ|ի|ը|ն|ս|դ)?"


def terms(profile):
    extra = profile.get("private_terms", [])
    if not isinstance(extra, list) or any(not text(t) for t in extra):
        raise BadInput("profile.private_terms: expected a list of words")
    ids = [profile[k] for k in ("id", "title") if text(profile.get(k))]
    voices = [c["voice"] for c in characters(profile) if text(c.get("voice"))]
    return {t.strip() for t in ids + voices + extra + [c["name"] for c in characters(profile)]}


def leak(own, other, files):
    def clean(x):  # Armenian stress and question marks sit inside words
        return re.sub("[՛՜՞]", "", unicodedata.normalize("NFC", x)).casefold()
    mine = {clean(t) for t in terms(own)}
    stop = []
    for file in files:
        try:
            body = clean(Path(file).read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError) as e:
            raise BadInput(f"{file}: {e}")
        for term in sorted(terms(other)):
            if clean(term) in mine:
                continue
            pattern = rf"(?<!\w){re.escape(clean(term))}{ENDINGS}(?!\w)"
            for m in re.finditer(pattern, body):
                stop.append(f"{file}:{body.count(chr(10), 0, m.start()) + 1}: {m[0]!r}")
    return stop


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


def release(profile, log, card, media):
    stop, dur = unsettled(log, approver_of(profile)) + rights(profile), media["duration"]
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
    return stop


def publish(media, reel, seconds, at, out):
    """Bind reel ID -> exact file, using the length Instagram itself shows."""
    if not text(reel, 3):
        raise BadInput("reel: expected the reel's ID")
    if abs(number(seconds, "seconds") - media["duration"]) > 0.5:
        return [f"Instagram shows {seconds} s, this file is {media['duration']} s: another cut was published"]
    moment(at)
    record = {"reel": reel, "sha256": media["sha256"], "duration": media["duration"], "published_at": at}
    try:
        with open(out, "x", encoding="utf-8") as f:
            f.write(json.dumps(record, indent=2) + "\n")
    except OSError as e:
        raise BadInput(f"{out}: {e.strerror}; a publication record is never overwritten")
    return []


def moment(value):
    try:
        t = datetime.fromisoformat(value)
    except (TypeError, ValueError):
        raise BadInput(f"time {value!r}: expected 2026-01-31T19:24+04:00")
    if t.tzinfo is None:
        raise BadInput(f"time {value!r}: time zone is missing")
    return t


def bound(now, record):
    """Metrics must be of the published reel; the age is computed, not typed."""
    if not text(now.get("reel")) or now["reel"] != record.get("reel"):
        raise BadInput("these numbers belong to another reel")
    hours = (moment(now.get("measured_at")) - moment(record.get("published_at"))).total_seconds() / 3600
    return {**now, "age_hours": round(number(hours, "hours since publication"), 1)}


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


def window(hours):
    return next((h for h, spare in WINDOWS if abs(hours - h) <= spare), None)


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
        elif now.get("mode") != base.get("mode") or now.get("mode") not in ("public", "trial"):
            notes.append("NOT COMPARABLE: mode must be public or trial, and the same for both")
        elif window(out["age_hours"]) is None or window(out["age_hours"]) != window(b["age_hours"]):
            notes.append("NOT COMPARABLE: measure both at the same age: 3 h, 4.5 h, 24 h, 72 h or 168 h")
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
    r = sub.add_parser("read")
    r.add_argument("log"), r.add_argument("file")
    r.add_argument("--stage", choices=("script", "cut"), required=True)
    r.add_argument("--verdict", choices=("PASS", "FAIL"), required=True)
    r.add_argument("--by", required=True), r.add_argument("--text", required=True)
    r = sub.add_parser("answer")
    r.add_argument("log"), r.add_argument("number", type=int), r.add_argument("file")
    r.add_argument("--status", choices=("fixed", "rejected"), required=True)
    r.add_argument("--by", required=True), r.add_argument("--why", required=True)
    r = sub.add_parser("script")
    r.add_argument("profile"), r.add_argument("log"), r.add_argument("file")
    r.add_argument("--author", required=True)
    r = sub.add_parser("speech")
    r.add_argument("profile"), r.add_argument("script"), r.add_argument("edit")
    for name in ("release", "publish"):
        r = sub.add_parser(name)
        r.add_argument("profile"), r.add_argument("log"), r.add_argument("card"), r.add_argument("video")
    r.add_argument("--reel", required=True), r.add_argument("--seconds", type=float, required=True)
    r.add_argument("--at", required=True), r.add_argument("--out", required=True)
    r = sub.add_parser("measure")
    r.add_argument("now"), r.add_argument("baseline", nargs="?"), r.add_argument("--published")
    r = sub.add_parser("leak")
    r.add_argument("own"), r.add_argument("other"), r.add_argument("files", nargs="+")
    a = ap.parse_args(argv)
    try:
        if a.cmd == "reach":
            print(json.dumps(reach(a.target, a.views, a.reach, a.market), indent=2))
            return 0
        if a.cmd == "measure":
            now = load(a.now)
            if a.published:
                now = bound(now, load(a.published))
            result = measure(now, load(a.baseline) if a.baseline else None)
            print(json.dumps(result, ensure_ascii=False, indent=2))
            return 0
        if a.cmd == "idea":
            stop = idea(load(a.card))
        elif a.cmd in ("read", "answer"):
            e = (add_read(a.log, a.file, a.stage, a.by, a.verdict, a.text) if a.cmd == "read"
                 else add_answer(a.log, a.number, a.file, a.status, a.by, a.why))
            print(json.dumps(e, ensure_ascii=False))
            return 0
        elif a.cmd == "script":
            stop = script_gate(load(a.profile), read_log(a.log), a.file, a.author)
        elif a.cmd == "speech":
            script = rows(a.script)
            stop = speech(load(a.profile), script, rows(a.edit))
            if not stop and not any(plain(r.get("text")) for r in script):
                print("RESULT: N/A (no words). Check actions and sound events by eye and ear")
                return 0
        elif a.cmd == "leak":
            stop = leak(load(a.own), load(a.other), a.files)
        else:
            media = inspect(a.video)
            print(json.dumps(media, indent=2))
            stop = release(load(a.profile), read_log(a.log), load(a.card), media)
            if a.cmd == "publish" and not stop:
                stop = publish(media, a.reel, a.seconds, a.at, a.out)
    except BadInput as e:
        print(f"BAD INPUT: {e}", file=sys.stderr)
        return 2
    for line in stop:
        print("STOP  " + line)
    print("RESULT: " + ("STOP" if stop else "GO"))
    return int(bool(stop))


if __name__ == "__main__":
    sys.exit(main())
