#!/usr/bin/env python3
"""Numbered contact sheet, so Tigran answers with numbers instead of a conversation.

    python3 tools/shortdrama/sheet.py out.jpg --title "ՔԱՍՏԻՆԳ · Անի" img1 img2 https://... [--cols 3]
    python3 tools/shortdrama/sheet.py out.jpg --video take1.mp4 take2.mp4      # first/middle/last frame per take

Images may be local files or URLs. Each tile gets a big number (1, 2, 3…); the file name → number map is
printed, so the answer «2» or «1-ը, բայց մազերը 3-ից» maps straight back to a generation id.
"""
import argparse, io, os, subprocess, sys, tempfile, urllib.request
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FONT = os.path.join(ROOT, "reels", "engines", "fonts", "Montserratarm-Bold.otf")
BG, FG, RED = (17, 17, 17), (255, 255, 255), (217, 4, 41)


def load(src):
    if src.startswith("http"):
        req = urllib.request.Request(src, headers={"User-Agent": "sheet/1.0"})
        return Image.open(io.BytesIO(urllib.request.urlopen(req, timeout=60).read())).convert("RGB")
    return Image.open(src).convert("RGB")


def video_frames(path):
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of",
                                "csv=p=0", path], capture_output=True, text=True).stdout.strip())
    tmp = tempfile.mkdtemp(prefix="sheet_")
    frames = []
    for k, t in enumerate((0.05, dur / 2, max(dur - 0.15, 0))):
        out = os.path.join(tmp, f"{k}.jpg")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{t}", "-i", path, "-frames:v", "1", out], check=True)
        frames.append(Image.open(out).convert("RGB"))
    w, h = frames[0].size
    strip = Image.new("RGB", (w * 3 + 16, h), BG)
    for k, f in enumerate(frames):
        strip.paste(f, (k * (w + 8), 0))
    return strip


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("items", nargs="+")
    ap.add_argument("--title", default="")
    ap.add_argument("--cols", type=int, default=0)
    ap.add_argument("--video", action="store_true")
    ap.add_argument("--tile", type=int, default=640, help="tile width in px")
    a = ap.parse_args()

    tiles = [video_frames(s) if a.video else load(s) for s in a.items]
    cols = a.cols or (1 if a.video else min(len(tiles), 3 if len(tiles) != 4 else 2))
    tw = a.tile * (3 if a.video else 1)
    th = max(int(t.height * tw / t.width) for t in tiles)
    rows = -(-len(tiles) // cols)
    pad, head = 16, 96 if a.title else 16
    sheet = Image.new("RGB", (cols * tw + (cols + 1) * pad, head + rows * (th + pad)), BG)
    d = ImageDraw.Draw(sheet)
    if a.title:
        d.text((pad, 24), a.title, font=ImageFont.truetype(FONT, 44), fill=FG)
    num = ImageFont.truetype(FONT, 72)
    for i, t in enumerate(tiles):
        t = t.resize((tw, int(t.height * tw / t.width)))
        x, y = pad + (i % cols) * (tw + pad), head + (i // cols) * (th + pad)
        sheet.paste(t, (x, y))
        label = str(i + 1)
        box = d.textbbox((0, 0), label, font=num)
        d.rectangle((x, y, x + box[2] + 36, y + box[3] + 28), fill=RED)
        d.text((x + 18, y + 6), label, font=num, fill=FG)
        print(f"{i + 1} = {a.items[i]}")
    sheet.save(a.out, quality=90)
    print(f"sheet: {a.out}  {sheet.size[0]}x{sheet.size[1]}")


if __name__ == "__main__":
    sys.exit(main())
