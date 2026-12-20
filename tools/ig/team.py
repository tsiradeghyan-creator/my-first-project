"""Local IG coordinator. Read-only unless a write command has --apply. No publishing."""
import argparse
from datetime import date, datetime, timedelta
import fcntl
import json
import os
from pathlib import Path
import re
from zoneinfo import ZoneInfo

from board import (APPROVED, DESIGN, NEW, PAGES, POSTED, REJECTED, SCRIPT, STAGES, Board,
                   atomic_write, day_of, fingerprint, resolve, single)
from sources import validate

ROOT = Path(__file__).resolve().parents[2]
STEPS = {"approve": (NEW, APPROVED), "script": (APPROVED, SCRIPT),
         "edit": (SCRIPT, DESIGN), "posted": (DESIGN, POSTED)}
YEREVAN = ZoneInfo("Asia/Yerevan")


def radar_status(root, day):
    path = root / "memory/trends-radar.md"
    section, dates = "", []
    for line in path.read_text().splitlines() if path.exists() else []:
        if line.startswith("## "):
            section = line
        match = re.match(r"^- \*\*\[(\d{4}-\d\d-\d\d)\]\*\* .+\]\(https?://[^/\s)]+[^\s)]*\)", line)
        if match and any(name in section for name in ("Hot right now", "Rising")):
            try:
                observed = date.fromisoformat(match[1])
            except ValueError:
                continue
            if observed <= day:
                dates.append(observed)
    latest = max(dates, default=None)
    return {"latest_signal": latest, "recent_14d": sum((day - d).days < 14 for d in dates),
            "refresh_web": latest is None or (day - latest).days > 2}


def report(root, day, boards):
    ig = root / "ig"
    monday = day - timedelta(days=day.weekday())
    scheduled = day - timedelta(days=(0, 1, 0, 1, 0, 1, 2)[day.weekday()])
    weeks = re.findall(r"^## Շաբաթ .*?(\d{4}-\d\d-\d\d)\s*\(agent 4", (ig / "analytics.md").read_text(), re.M)
    if len(weeks) != len(set(weeks)):
        raise ValueError("Duplicate weekly analytics. Reconcile existing reports")
    pending, pages = [], {}
    for path in sorted((ig / "usage").glob("*.json")):
        ledger = json.loads(path.read_text())
        validate(ledger, path.stem)
        pending.extend(key for key, rows in ledger.items()
                       if any(r["status"] == "pending" for r in rows.values()))
    for page, board in boards.items():
        cards = board.cards.values()
        titles, repeats = {}, []
        for c in cards:
            name = fingerprint(c.title)
            if name in titles:
                repeats.append([titles[name], c.key])
            titles[name] = c.key
        pages[page] = {
            "counts": {stage: sum(c.stage == stage for c in cards) for stage in STAGES},
            "missing_on_date": board.missing(day),
            "missing_last_scheduled": board.missing(scheduled),
            "awaiting_ideas_by_date": sorted({day_of(c.key) for c in cards if c.stage == NEW}),
            "write_script": [c.key for c in cards if c.stage == APPROVED and not c.blocked],
            "review_script": [c.key for c in cards if c.stage == SCRIPT and not c.blocked],
            "review_design": [c.key for c in cards if c.stage == DESIGN and not c.blocked],
            "blocked": [c.key for c in cards if c.blocked],
            "review_repeats": repeats,
        }
    return {"date": day, "last_ideas_date": scheduled, "pages": pages,
            "radar": radar_status(root, day), "unsettled_calls": pending,
            "last_analytics_end": max(weeks, default=None),
            "analytics_week_ending": monday, "analytics_recorded": monday.isoformat() in weeks}


def transition(ig, board, card, args, today):
    action = args.action
    if action == "reject":
        if card.stage == POSTED:
            raise ValueError("Record published corrections separately")
        target, note = REJECTED, "reject · " + single(args.reason, "public-safe reason")
    else:
        required, target = STEPS[action]
        if card.stage not in (required, target):
            raise ValueError(f"{card.key}: {action} requires {required}. Current stage {card.stage}")
        if card.blocked:
            raise ValueError(f"{card.key}: resolve the recorded block first")
        note = action
    if action in ("approve", "reject", "edit", "posted"):
        if not args.confirmed:
            raise ValueError("Requires explicit human confirmation for this step")
        note += " · confirmed"
    if action in ("script", "edit"):
        ref = single(args.ref, "private deliverable label or repo path")
        if "://" in ref:
            raise ValueError("Use a non-sensitive label, not a private URL")
        note += " · " + ref
    kw = card.keyword
    if action == "script":
        if kw and args.keyword and args.keyword != kw:
            raise ValueError("Keyword disagrees with the approved idea")
        kw = kw or args.keyword
        if not kw or not re.fullmatch(r"-|[Ա-Ֆ]+", kw):
            raise ValueError("Legacy idea: specify --keyword WORD or --keyword - for no DM")
        if kw == "-" and re.search(r"\bkeyword\b", card.field("CTA"), re.I):
            raise ValueError("The approved CTA needs a keyword")
        note += " · Keyword: " + kw
    if action == "edit":
        if not args.qc:
            raise ValueError("Confirm QC of the actual rendered file first")
        note += " · QC"
    if action == "posted":
        if not re.fullmatch(r"https://(?:www\.)?instagram\.com/(?:reel|p)/[\w-]+/?", args.url or "", re.ASCII):
            raise ValueError("Supply the canonical link of the already published post")
        published = args.published
        if not published or not day_of(card.key) <= published <= today:
            raise ValueError("Provide the actual publication date within the card lifetime")
        note += f" · {published} · {args.url} · " + single(args.footage, "footage used")
    if action in ("script", "edit", "posted"):
        if kw and kw != "-":
            if not re.fullmatch(r"[Ա-Ֆ]+", kw) or not (ig / "comments" / f"{kw}.md").read_text().strip():
                raise ValueError("Missing keyword DM draft")
    marker = "  - Handoff: " + note
    if card.stage == target:
        if marker not in card.text.splitlines():
            raise ValueError("Already at target with different evidence, review before changing")
        return board
    return board.move(card, target, note)


def learn(text, key, reason, today):
    page = PAGES[key[0]]
    header = "## @" + page + "\n"
    if header not in text:
        raise ValueError("Missing lessons section for " + page)
    entry = f" · {key} · {reason}"
    if any(line.endswith(entry) for line in text.splitlines()):
        return text
    return text.replace(header, header + f"- {today}{entry}\n", 1)


def run(args, root=ROOT):
    today = datetime.now(YEREVAN).date()
    ig = root / "ig"
    # A stable directory lock survives file replacement in this checkout.
    fd = os.open(ig, os.O_RDONLY | os.O_DIRECTORY)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX)
        paths = {p: ig / name / "board.md" for p, name in PAGES.items()}
        boards = {p: Board(p, path.read_text()) for p, path in paths.items()}
        lesson_path = ig / "learnings.md"
        lessons = revised = lesson_path.read_text()
        if args.command == "status":
            return report(root, args.date or today, boards)
        if args.command == "add":
            page = args.page
            after = boards[page].add(args.date, json.loads(args.file.read_text()))
        else:
            key = resolve(args.key, args.batch)
            page = key[0]
            if key not in boards[page].cards:
                raise ValueError(f"Missing card {key}")
            card = boards[page].cards[key]
            after = transition(ig, boards[page], card, args, today)
            if args.action == "reject":
                revised = learn(lessons, key, args.reason.strip(), today)
        before = boards[page]
        changed = [k for k, c in after.cards.items()
                   if k not in before.cards or c.text != before.cards[k].text]
        if args.apply:
            if before.text != after.text:
                atomic_write(paths[page], after.text)
            # If interrupted here, replaying the identical rejection repairs just the missing lesson.
            if revised != lessons:
                atomic_write(lesson_path, revised)
        return {"apply": args.apply, "changed_cards": changed, "lesson_added": revised != lessons,
                "preview": [] if args.apply else [after.cards[k].text for k in changed]}
    finally:
        os.close(fd)


def parser():
    cli = argparse.ArgumentParser(description=__doc__)
    commands = cli.add_subparsers(dest="command", required=True)
    status = commands.add_parser("status", help="check boards and report pending work")
    status.add_argument("--date", type=date.fromisoformat, help="as-of date in Yerevan")
    add = commands.add_parser("add", help="preview or append reviewed ideas")
    add.add_argument("page", choices=PAGES)
    add.add_argument("date", type=date.fromisoformat)
    add.add_argument("file", type=Path)
    move = commands.add_parser("move", help="advance one card, or record a rejection")
    move.add_argument("key")
    move.add_argument("action", choices=[*STEPS, "reject"])
    move.add_argument("--batch", type=date.fromisoformat)
    move.add_argument("--confirmed", action="store_true", help="attest explicit human confirmation")
    move.add_argument("--ref", help="script or design label")
    move.add_argument("--keyword", help="legacy script CTA word, or - if none")
    move.add_argument("--qc", action="store_true")
    move.add_argument("--url")
    move.add_argument("--published", type=date.fromisoformat)
    move.add_argument("--footage")
    move.add_argument("--reason")
    for cmd in (add, move):
        cmd.add_argument("--apply", action="store_true")
    return cli


if __name__ == "__main__":
    try:
        print(json.dumps(run(parser().parse_args()), ensure_ascii=False, indent=2, default=str))
    except (ValueError, OSError) as exc:
        raise SystemExit(f"IG: {exc}")
