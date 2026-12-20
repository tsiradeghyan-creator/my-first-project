"""Offline claim ledger for the two scheduled IG pages. Never contacts providers."""
import argparse
import fcntl
import json
import os
import re
import tempfile
from datetime import date
from decimal import Decimal
from pathlib import Path

USAGE = Path(__file__).resolve().parents[2] / "ig/usage"
APIFY = {"peers": "0.15", "posts": "0.10", "comments": "0.10"}
PROVIDERS = ("apify", "firecrawl")
OUTCOMES = ("ok", "failed", "exhausted")


def job_type(key):
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}:[MA]:(peers|posts|comments)", key):
        raise ValueError("use YYYY-MM-DD:M:peers, page M/A and peers/posts/comments")
    date.fromisoformat(key[:10])
    return key.split(":")[2]


def amount(value, provider):
    pattern = r"[0-9]+(?:\.[0-9]+)?" if provider == "apify" else r"[0-9]+"
    if not isinstance(value, str) or not re.fullmatch(pattern, value):
        raise ValueError(f"invalid {provider} amount (USD decimal or whole credits)")
    return Decimal(value)


def validate(ledger, month):
    # Refuse a damaged file rather than treating its reservations as zero.
    if not isinstance(ledger, dict):
        raise ValueError("invalid ledger")
    for key, attempts in ledger.items():
        kind = job_type(key)
        if key[:7] != month or not isinstance(attempts, dict) or not attempts:
            raise ValueError("invalid monthly job")
        for provider, entry in attempts.items():
            if provider not in PROVIDERS or not isinstance(entry, dict):
                raise ValueError("invalid provider record")
            if set(entry) != {"status", "cap", "spent"} or entry["status"] not in (*OUTCOMES, "pending"):
                raise ValueError("invalid claim")
            if amount(entry["cap"], provider) <= 0 or (provider == "apify" and entry["cap"] != APIFY[kind]):
                raise ValueError("invalid cap")
            if entry["status"] == "pending":
                if entry["spent"] is not None:
                    raise ValueError("invalid pending charge")
            else:
                amount(entry["spent"], provider)


def save(path, ledger):
    with tempfile.NamedTemporaryFile("w", dir=path.parent, delete=False) as temp:
        try:
            json.dump(ledger, temp, indent=2, sort_keys=True)
            temp.write("\n")
            temp.flush()
            os.fsync(temp.fileno())
            os.replace(temp.name, path)
        finally:
            Path(temp.name).unlink(missing_ok=True)


def choose(ledger, args):
    attempts = ledger.get(args.key, {})
    for provider, entry in attempts.items():
        if entry["status"] in ("pending", "ok"):
            return {"action": "hold" if entry["status"] == "pending" else "reuse",
                    "provider": provider, **entry}
    limits = {"apify": (args.apify_usd, APIFY[job_type(args.key)]),
              "firecrawl": (args.firecrawl_credits, args.cost)}
    for provider, (balance, cap) in limits.items():
        if provider in attempts or balance is None or cap is None:
            continue
        limit = amount(cap, provider)
        if not limit:
            raise ValueError("the Firecrawl upper bound must be positive")
        # Confirmed balance is current, so only subtract unresolved claims again.
        pending = spent = Decimal(0)
        blocked = False
        for key, entries in ledger.items():
            if provider not in entries:
                continue
            row = entries[provider]
            if row["status"] == "pending":
                pending += Decimal(row["cap"])
            else:
                paid = Decimal(row["spent"])
                spent += paid
                if paid > Decimal(row["cap"]):
                    blocked = True
                if row["status"] == "exhausted" and (provider == "apify" or key[:10] == args.key[:10]):
                    blocked = True
        available = amount(balance, provider) - pending
        if provider == "apify":
            available = min(available, Decimal("5") - spent - pending)
        if blocked or available < limit:
            continue
        if args.command == "claim":
            ledger.setdefault(args.key, {})[provider] = {"status": "pending", "cap": cap, "spent": None}
        return {"action": "call" if args.command == "claim" else "eligible",
                "provider": provider, "cap": cap, "unit": "USD" if provider == "apify" else "credits"}
    return {"action": "free", "provider": "web/radar"}


def finish(ledger, args):
    entry = ledger.get(args.key, {}).get(args.provider)
    if not entry:
        raise ValueError("no reservation for this job and provider")
    paid = amount(args.spent, args.provider)
    if entry["status"] != "pending":
        if entry["status"] != args.status or Decimal(entry["spent"]) != paid:
            raise ValueError("record already settled with a different outcome")
    else:
        entry.update(status=args.status, spent=args.spent)
    return {"action": "recorded", "provider": args.provider, **entry,
            "over_cap": paid > Decimal(entry["cap"])}


def run(argv=None, directory=USAGE):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for cmd in ("plan", "claim"):
        sub = commands.add_parser(cmd)
        sub.add_argument("key", help="YYYY-MM-DD:M:peers (Yerevan run date)")
        sub.add_argument("--apify-usd", help="confirmed remaining free Apify USD")
        sub.add_argument("--firecrawl-credits", help="confirmed remaining included credits")
        sub.add_argument("--cost", help="Firecrawl maximum credits for this batch")
    sub = commands.add_parser("finish")
    sub.add_argument("key")
    sub.add_argument("provider", choices=PROVIDERS)
    sub.add_argument("status", choices=OUTCOMES)
    sub.add_argument("spent", help="confirmed USD for Apify, whole credits for Firecrawl")
    args = parser.parse_args(argv)
    job_type(args.key)
    path = directory / (args.key[:7] + ".json")
    if args.command == "plan" and not directory.exists():
        return choose({}, args)
    directory.mkdir(parents=True, exist_ok=True)
    # Directory lock survives renaming the monthly file. One local checkout only.
    fd = os.open(directory, os.O_RDONLY | os.O_DIRECTORY)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX)
        ledger = json.loads(path.read_text()) if path.exists() else {}
        validate(ledger, args.key[:7])
        result = finish(ledger, args) if args.command == "finish" else choose(ledger, args)
        if result["action"] in ("call", "recorded"):
            save(path, ledger)
        return result
    finally:
        os.close(fd)


if __name__ == "__main__":
    try:
        print(json.dumps(run(), sort_keys=True))
    except (ValueError, OSError) as error:
        raise SystemExit(f"Do not call a provider. Reconcile the ledger or use free sources. {error}")
