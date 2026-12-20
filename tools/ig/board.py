"""Lossless edits of the two real IG Markdown boards. No network or model calls."""
from dataclasses import dataclass
from datetime import date
import os
from pathlib import Path
import re
import tempfile
import unicodedata
from urllib.parse import urlsplit

PAGES = {"M": "maghakianscripts", "A": "ani_maghaqia"}
NEW, APPROVED, SCRIPT, DESIGN, POSTED, REJECTED = (
    "Նոր գաղափարներ", "Հաստատված", "Սցենարը պատրաստ", "Դիզայնը պատրաստ",
    "Հրապարակված", "Մերժված",
)
STAGES = (NEW, APPROVED, SCRIPT, DESIGN, POSTED, REJECTED)
# Preserve the established short IDs for the 2026 archive. Never recycle one next year.
ID = r"[MA]-(?:\d{8}|\d{4})-[1-5B]"
CARD = re.compile(rf"^- \*\*({ID}) · (.+?)\*\*")
FIELDS = ("Hook 1", "Hook 2", "Format", "Why now", "Material", "CTA", "Risk")


def day_of(key):
    stamp = key.split("-")[1]
    if len(stamp) == 4:
        stamp = "2026" + stamp
    return date.fromisoformat(f"{stamp[:4]}-{stamp[4:6]}-{stamp[6:]}")


def make_id(page, day, slot):
    stamp = day.strftime("%m%d" if day.year == 2026 else "%Y%m%d")
    return f"{page}-{stamp}-{slot}"


def resolve(key, batch):
    if re.fullmatch("[MA][1-5]", key) and batch:
        return make_id(key[0], batch, key[1])
    if not re.fullmatch(ID, key):
        raise ValueError("Use the exact board ID, or M2/A1 with --batch YYYY-MM-DD from the original session")
    if batch and batch != day_of(key):
        raise ValueError("ID and batch date disagree")
    return key


def single(value, field):
    if not isinstance(value, str) or not value.strip() or len(value.splitlines()) != 1:
        raise ValueError(f"{field} must be a non-empty single line")
    return value.strip()


def fingerprint(title):
    text = unicodedata.normalize("NFKC", title).casefold()
    return "".join(re.findall(r"\w+", re.sub(r"^(reel|carousel|story)\s+", "", text)))


def atomic_write(path, text):
    """Replace on the same filesystem. The caller serializes read/modify/write."""
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent, delete=False) as f:
        try:
            f.write(text)
            f.flush()
            os.fsync(f.fileno())
            os.chmod(f.name, path.stat().st_mode & 0o777)
            os.replace(f.name, path)
        finally:
            Path(f.name).unlink(missing_ok=True)


@dataclass
class Card:
    key: str
    title: str
    stage: str
    start: int
    end: int
    text: str

    @property
    def blocked(self):
        return bool(re.search(r"\bBlocked:", self.text, re.I))

    @property
    def keyword(self):
        # Some 2026 briefs specify the keyword in prose, before the structured field existed.
        declared = self.field("Keyword")
        if declared:
            return declared
        content = self.field("CTA") or self.text
        found = re.search(r"(?i:\bkeyword)(?: «|: )([Ա-Ֆ]+)(?=[» .]|$)", content, re.M)
        return found[1] if found else ""

    def field(self, name):
        match = re.search(rf"(?:^  - | · ){re.escape(name)}: (.+?)(?= · Hook 2: |$)", self.text, re.M)
        return match[1].strip() if match else ""


class Board:
    def __init__(self, page, text):
        self.page, self.text = page, text
        self.cards, self.headings = {}, {}
        self.lines = text.splitlines(keepends=True)
        if self.lines and not self.lines[-1].endswith("\n"):
            self.lines[-1] += "\n"
        stage = batch = None
        for i, line in enumerate(self.lines):
            if line.startswith("## "):
                stage, batch = line[3:].strip(), None
                if stage in STAGES:
                    if stage in self.headings:
                        raise ValueError(f"{page}: duplicate section {stage}")
                    self.headings[stage] = i
            if stage == NEW and line.startswith("### "):
                batch = date.fromisoformat(line[4:14])
            if not re.match(r"^- (?:\*\*)?[A-Z]-\d", line):
                continue
            m = CARD.match(line)
            if not m or stage not in STAGES:
                raise ValueError(f"{page}:{i + 1}: malformed card or wrong section")
            key, title = m.groups()
            day = day_of(key)
            if (key in self.cards or key[0] != page or key != make_id(page, day, key[-1])
                    or (stage == NEW and day != batch)):
                raise ValueError(f"{page}:{i + 1}: duplicate, wrong page or wrong date for {key}")
            if key.endswith("-B") and (page != "M" or stage not in (DESIGN, POSTED, REJECTED)):
                raise ValueError(f"Invalid night-shift card {key}")
            # Card bodies are indented. Never pick up the next batch's research or agent 4's notes.
            end = i + 1
            while end < len(self.lines) and self.lines[end].startswith("  "):
                end += 1
            card = Card(key, title, stage, i, end, "".join(self.lines[i:end]).rstrip())
            self.cards[key] = card
            if stage == NEW:
                for name in FIELDS:
                    if not card.field(name):
                        raise ValueError(f"{key}: missing {name}")
                if card.field("Hook 1") == card.field("Hook 2"):
                    raise ValueError(f"{key}: duplicate hooks")
        for name in STAGES[:-1]:
            if name not in self.headings:
                raise ValueError(f"{page}: missing section {name}")

    def missing(self, day):
        return [key for n in range(1, 6) if (key := make_id(self.page, day, n)) not in self.cards]

    def add(self, day, items):
        """Insert missing slots only, including after partial completion or approval."""
        if not isinstance(items, list) or not 1 <= len(items) <= 5:
            raise ValueError("A batch is a JSON list of 1–5 reviewed ideas")
        lines = self.lines.copy()
        heading = f"### {day}"
        start = self.headings[NEW] + 1
        stop = next((i for i in range(start, len(lines)) if lines[i].startswith("## ")), len(lines))
        index = next((i for i in range(start, stop) if lines[i].startswith(heading)), None)
        if index is None:
            index = next((i for i in range(start, stop) if lines[i].startswith("### ")
                          and lines[i][:14] < heading), stop)
            lines[index:index] = [heading + " (agent 1)\n", "\n"]
            index += 2
        else:
            index = next((i for i in range(index + 1, stop) if lines[i].startswith("### ")), stop)
        titles = {fingerprint(c.title): c.key for c in self.cards.values()}
        seen = set()
        for item in items:
            key, block = idea(self.page, day, item)
            if key in seen:
                raise ValueError(f"Repeated slot {key}")
            seen.add(key)
            if key in self.cards:
                if self.cards[key].text.split("\n  - Handoff:", 1)[0] != block:
                    raise ValueError(f"{key} exists with different content. Re-read the board")
                continue
            name = fingerprint(item["title"])
            if not name or name in titles:
                raise ValueError(f"{key}: title empty or already used by {titles.get(name)}")
            titles[name] = key
            lines.insert(index, block + "\n\n")
            index += 1
        result = Board(self.page, "".join(lines))
        if set(result.cards) != set(self.cards) | seen:
            raise ValueError("Unexpected card changes. Check the batch headings")
        return result

    def move(self, card, target, note):
        lines = self.lines.copy()
        if target == REJECTED and target not in self.headings:
            lines.append(f"\n## {REJECTED}\n")
            pos = len(lines)
        else:
            pos = self.headings[target] + 1
        lines[pos:pos] = [card.text + "\n  - Handoff: " + note + "\n\n"]
        # All normal transitions go forward. Rejection can also come after a user reordered sections.
        shift = 1 if pos <= card.start else 0
        del lines[card.start + shift:card.end + shift]
        result = Board(self.page, "".join(lines))
        if result.cards.keys() != self.cards.keys() or result.cards[card.key].stage != target:
            raise ValueError("Unexpected card changes. Check the board structure")
        return result


def idea(page, day, data):
    if not isinstance(data, dict) or type(data.get("slot")) is not int or not 1 <= data["slot"] <= 5:
        raise ValueError("Expected an idea with integer slot 1–5")
    key = make_id(page, day, data["slot"])
    fields = ("title", "hook1", "hook2", "format", "why", "material", "cta", "risk",
              "source", "observed", "test")
    d = {f: single(data.get(f), f) for f in fields}
    if set(data) - set(fields) - {"slot", "keyword"}:
        raise ValueError(f"{key}: unknown field")
    if "**" in d["title"] or fingerprint(d["hook1"]) == fingerprint(d["hook2"]):
        raise ValueError(f"{key}: check title and two distinct hooks")
    url = urlsplit(d["source"])
    if not ((url.scheme == "https" and url.hostname and url.username is None
             and not url.query and not url.fragment and not re.search(r"\s", d["source"]))
            or d["source"] in ("ig/analytics.md", "ig/learnings.md", "memory/trends-radar.md")):
        raise ValueError(f"{key}: use a canonical public HTTPS source or named team evidence file")
    if date.fromisoformat(d["observed"]) > day:
        raise ValueError(f"{key}: future evidence")
    keyword = data.get("keyword", "-")
    if not isinstance(keyword, str) or not re.fullmatch(r"-|[Ա-Ֆ]+", keyword):
        raise ValueError(f"{key}: use a single uppercase Armenian keyword")
    named = re.search(r"(?i:\bkeyword) «([Ա-Ֆ]+)»", d["cta"])
    if (named and keyword != named[1]) or (keyword == "-" and re.search(r"\bkeyword\b", d["cta"], re.I)):
        raise ValueError(f"{key}: match the keyword to the approved CTA")
    return key, "\n".join([
        f"- **{key} · {d['title']}**",
        f"  - Hook 1: {d['hook1']} · Hook 2: {d['hook2']}",
        f"  - Format: {d['format']}",
        f"  - Why now: {d['why']}",
        f"  - Source: {d['source']} ({d['observed']})",
        f"  - Material: {d['material']}",
        f"  - CTA: {d['cta']}",
        f"  - Keyword: {keyword}",
        f"  - Risk: {d['risk']}",
        f"  - Test: {d['test']}",
    ])
