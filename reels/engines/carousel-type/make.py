#!/usr/bin/env python3
"""Type-only carousel: one thought per slide, two colours per slide, one fixed grid.

Usage: python3 make.py specs/<name>.json <out_dir>
Needs Pillow and numpy. Rules behind the layout: memory/design-references.md.
"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
FONTS = HERE.parent / "fonts"
LOGO = ROOT / ".claude/skills/director-desk/assets/maghakian_logo_light.png"
W, H, M = 1080, 1440, 86            # 3:4, margin 8%
MAXW, MAXH, MAXCAP = W - 2 * M, 800, 250
BIG, SMALL = str(FONTS / "Bebas-Arm.ttf"), str(FONTS / "Montserratarm-SemiBold.otf")


def rgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


def contrast(a, b):
    def lum(c):
        v = [x / 255 for x in rgb(c)]
        v = [x / 12.92 if x <= .03928 else ((x + .055) / 1.055) ** 2.4 for x in v]
        return .2126 * v[0] + .7152 * v[1] + .0722 * v[2]
    x, y = sorted((lum(a), lum(b)))
    return (y + .05) / (x + .05)


def ink_left(f, t):
    """Empty pixels before the first letter, so the letter itself sits on the margin."""
    a = np.asarray(Image.Image()._new(f.getmask2(t, "L", anchor="ls")[0]))
    return int(np.argmax((a > 128).any(axis=0)))


def headline(d, lines, ink):
    """Largest size where every line fits; ink block centred vertically."""
    for size in range(420, 60, -2):
        f = ImageFont.truetype(BIG, size)
        cap = -f.getbbox("Ե", anchor="ls")[1]
        step = round(cap * 1.24)
        if cap <= MAXCAP and step * (len(lines) - 1) + cap <= MAXH and \
           max(f.getbbox(t, anchor="ls")[2] for t in lines) <= MAXW:
            break
    top = (H - (step * (len(lines) - 1) + cap)) / 2
    for i, t in enumerate(lines):
        x0 = f.getmask2(t, "L", anchor="ls")[1][0] + ink_left(f, t)
        d.text((M - x0, top + cap + i * step), t, font=f, fill=ink, anchor="ls",
               stroke_width=max(1, size // 130), stroke_fill=ink)


def render(s, i, n, handle):
    field, ink = s["field"], s["ink"]
    assert contrast(field, ink) >= 4.5, f"slide {i}: contrast {contrast(field, ink):.1f}"
    im = Image.new("RGB", (W, H), field)
    d = ImageDraw.Draw(im)
    sm = ImageFont.truetype(SMALL, 30)
    d.text((M, M), f"{i}. ՏԵՍԱՐԱՆ", font=sm, fill=ink, anchor="lt")
    d.text((M, M + 44), s["slug"], font=sm, fill=ink, anchor="lt")
    headline(d, s["lines"], ink)
    a = Image.open(LOGO).convert("RGBA").getchannel("A")
    a = a.crop(a.point(lambda v: 255 * (v > 40)).getbbox())
    a = a.resize((250, round(a.height * 250 / a.width)), Image.LANCZOS)
    im.paste(Image.new("RGB", a.size, ink), (M, H - M - a.height), a)
    d.text((W - M, H - M), handle if i == n else f"{i}/{n}", font=sm, fill=ink, anchor="rs")
    # paper: fine grain plus soft fibre, same on field and letters
    r = np.random.default_rng(i)
    fine = r.normal(0, 1, (H, W))
    soft = Image.fromarray(r.normal(128, 40, (H // 3, W // 3)).clip(0, 255).astype("uint8"))
    soft = (np.asarray(soft.resize((W, H), Image.BICUBIC)).astype(float) - 128) / 40
    out = np.asarray(im).astype(float) + (fine * 3.4 + soft * 1.3)[..., None]
    return Image.fromarray(out.clip(0, 255).astype("uint8"))


def main():
    spec, out = json.loads(Path(sys.argv[1]).read_text()), Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    n, ims = len(spec["slides"]), []
    for i, s in enumerate(spec["slides"], 1):
        im = render(s, i, n, spec["handle"])
        im.save(out / f"slide-{i:02d}.png")
        ims.append(im.resize((540, 720), Image.LANCZOS))
        print(i, s["field"], s["ink"], round(contrast(s["field"], s["ink"]), 1))
    cols = 4
    sheet = Image.new("RGB", (cols * 560 + 20, -(-n // cols) * 740 + 20), "#FFFFFF")
    for k, im in enumerate(ims):
        sheet.paste(im, (20 + k % cols * 560, 20 + k // cols * 740))
    sheet.save(out / "overview.png")


main()
