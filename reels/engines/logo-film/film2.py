"""Logo film v2: the red triangle leaves the "i", lives twelve lives and comes back. 555 frames, 30 fps, 120 BPM (beat = 15 frames).
python film2.py <renders3d> <out> [sheet|frames a,b,c|video]      Needs skia-python, numpy, pillow, opencv, ffmpeg. Sound: film2_audio.py"""
import math, random, re, subprocess, sys
from functools import lru_cache
from pathlib import Path
import cv2, numpy as np, skia

HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[2]
W, H, N, FPS = 1080, 1920, 555, 30
K, WH, RD = skia.Color(0, 0, 0), skia.Color(255, 255, 255), skia.Color(217, 4, 41)
G1, G2 = skia.Color(120, 120, 120), skia.Color(200, 200, 200)
R3 = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
TF = {k: skia.Typeface.MakeFromFile(str(p)) for k, p in dict(b=HERE.parent / "fonts/Bebas-Arm.ttf", m=HERE.parent / "fonts/Montserratarm-SemiBold.otf",
      r=HERE.parent / "fonts/Montserratarm-Medium.otf", t=ROOT / ".claude/skills/director-desk/fonts/FreeMono.ttf").items()}

# ---------- small helpers
def cl(x, a=0., b=1.): return max(a, min(b, x))
def lerp(a, b, t): return a + (b - a) * t
def out(t, p=3): return 1 - (1 - cl(t)) ** p
def inout(t): t = cl(t); return t * t * (3 - 2 * t)
def back(t, s=1.9): t = cl(t) - 1; return t * t * ((s + 1) * t + s) + 1
def fill(col, a=1.): p = skia.Paint(AntiAlias=True, Color=col); p.setAlphaf(cl(a)); return p
def line(col, w=2, a=1., cap=False):
    p = fill(col, a); p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(w); p.setStrokeJoin(skia.Paint.kRound_Join)
    if cap: p.setStrokeCap(skia.Paint.kRound_Cap)
    return p
@lru_cache(4096)
def font(k, s): f = skia.Font(TF[k], s); f.setSubpixel(True); f.setEdging(skia.Font.Edging.kAntiAlias); return f
def tw(t, k, s, track=0): return font(k, s).measureText(t) + track * max(0, len(t) - 1)
def text(c, t, x, y, k="m", s=24, col=WH, al="l", track=0, a=1., paint=None):
    p = paint or fill(col, a); w = tw(t, k, s, track); x -= dict(l=0, c=w / 2, r=w)[al]
    if not track: c.drawString(t, x, y, font(k, s), p); return
    for ch in t: c.drawString(ch, x, y, font(k, s), p); x += font(k, s).measureText(ch) + track
def fit(t, k, w, mx=2000): return min(mx, 100 * w / tw(t, k, 100))
def poly(pts, close=True):
    p = skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]
    if close: p.close()
    return p
def ln(c, x0, y0, x1, y1, col, w=2, a=1.): c.drawLine(x0, y0, x1, y1, line(col, w, a))
def cross(c, x, y, r, col, w=2, a=1.): ln(c, x - r, y, x + r, y, col, w, a); ln(c, x, y - r, x, y + r, col, w, a)

# ---------- signature: every letter is its own path, the triangle is three points
SVG = (HERE.parent / "logo/maghakian-logo-horizontal-light.svg").read_text()
def svgpath(d):                                       # absolute M L H V Q T C S Z, which is all the logo file uses
    p = skia.Path(); x = y = 0.; ctl = None
    for cmd, arg in re.findall(r"([A-Za-z])([^A-Za-z]*)", d):
        v = [float(n) for n in re.findall(r"-?\d*\.?\d+(?:e-?\d+)?", arg)]; k = dict(M=2, L=2, H=1, V=1, Q=4, T=2, C=6, S=4, Z=0)[cmd]
        if not k: p.close(); ctl = None; continue
        for i in range(0, len(v), k):
            a = v[i:i + k]
            if cmd == "M" and i == 0: p.moveTo(*a)
            elif cmd in "ML": p.lineTo(*a)
            elif cmd == "H": a = [a[0], y]; p.lineTo(*a)
            elif cmd == "V": a = [x, a[0]]; p.lineTo(*a)
            elif cmd in "QT":
                if cmd == "T": a = ([2 * x - ctl[0], 2 * y - ctl[1]] if ctl else [x, y]) + a
                p.quadTo(*a); ctl = a[0:2]
            else:
                if cmd == "S": a = ([2 * x - ctl[0], 2 * y - ctl[1]] if ctl else [x, y]) + a
                p.cubicTo(*a); ctl = a[2:4]
            if cmd not in "QTCS": ctl = None
            x, y = a[-2:]
    return p
P = [(svgpath(d), c) for d, c in re.findall(r'd="([^"]+)" fill="(#\w+)"', SVG)]
TRI0 = [(776.49, 499.60), (765.03, 515.96), (788.13, 519.94)]
INK = [p for p, c in P if c != "#D90429"]
SCR = INK[-1]; LET = sorted(INK[:-1], key=lambda p: p.getBounds().left())
_b = skia.Rect(); _all = skia.Path(); [_all.addPath(p) for p in INK]; _b = _all.getBounds()
LX, LY, LW, LH = _b.left(), _b.top(), _b.width(), _b.height()
def lm(cx, cy, w):                                    # logo space -> canvas
    k = w / LW; return lambda x, y: (cx + (x - LX - LW / 2) * k, cy + (y - LY - LH / 2) * k)
def on(c, cx, cy, w): k = w / LW; c.translate(cx, cy); c.scale(k, k); c.translate(-LX - LW / 2, -LY - LH / 2)
def logo(c, cx, cy, w, ink, tri=RD, a=1., paint=None):
    c.save(); on(c, cx, cy, w); p = paint or fill(ink, a); [c.drawPath(q, p) for q in INK]
    if tri is not None: tripts(c, TRI0, tri, 3 , a)
    c.restore()
def tripts(c, pts, col, r=0, a=1.):
    q = poly(pts); c.drawPath(q, fill(col, a))
    if r: c.drawPath(q, line(col, r, a))
def triat(cx, cy, w): m = lm(cx, cy, w); return [m(*q) for q in TRI0]
def mixp(A, B, t): return [(lerp(a[0], b[0], t), lerp(a[1], b[1], t)) for a, b in zip(A, B)]
def cen(p): return sum(x for x, _ in p) / 3, sum(y for _, y in p) / 3
def eq(cx, cy, r, rot=0): return [(cx + r * math.cos(math.radians(rot + a)), cy + r * math.sin(math.radians(rot + a))) for a in (-90, 150, 30)]   # top, left, right

TITLES = [t.strip("«» ") for t in re.findall(r"^\| \d+ \| [^|]+ \| ([^|]+) \|", (ROOT / ".claude/skills/maghakian-brand/portfolio.md").read_text(), re.M)]
YEARS = re.findall(r"^\| \d+ \| ([^|]+) \|", (ROOT / ".claude/skills/maghakian-brand/portfolio.md").read_text(), re.M)

# ---------- technical layer, drawn over every shot
def barcode(c, x, y, w, h, col, a=1., seed=7):
    r = random.Random(seed); q = x
    while q < x + w - 8: k = r.choice((2, 2, 3, 5, 7)); c.drawRect(skia.Rect.MakeXYWH(q, y, k, h), fill(col, a)); q += k + r.choice((2, 3, 4, 6))
def hud(c, f, n, stage, col, mode=0, t=0.):
    F = int(f); a = 1.; tc = f"00:00:{F // 30:02d}:{F % 30:02d}"; s = 23; tr = 2.2
    ln(c, 60, 176, 60 + 960 * out(t * 5), 176, col, 2)
    text(c, "MAGHAKIAN SCRIPTS", 60, 156, "m", s, col, track=tr); text(c, "TC " + tc, 1020, 156, "m", s, col, "r", track=tr)
    text(c, f"ԿԱԴՐ {n:02d}/16", 60, 212, "m", s, col, track=tr); text(c, stage, 1020, 212, "m", s, col, "r", track=tr)
    for x in (60, 1020):
        for y in ((300, 1560) if mode < 3 else (300,)): cross(c, x, y, 11, col)
    if mode < 2:                                      # ruler on the side
        for i in range(21): ln(c, 1020 - (26 if i % 5 == 0 else 13), 420 + i * 48, 1020, 420 + i * 48, col, 2, .8)
        yy = 420 + 960 * ((F % 60) / 60); c.drawPath(poly([(982, yy), (964, yy - 9), (964, yy + 9)]), fill(col))
    if mode == 1:
        c.save(); c.translate(76, 960); c.rotate(-90); text(c, "ԵՐԵՎԱՆ  40.18 N  44.51 E", 0, 0, "m", 20, col, "c", track=3); c.restore()
    ln(c, 60, 1640, 1020, 1640, col, 2, .45); px = 60 + 960 * f / N; ln(c, 60, 1640, px, 1640, col, 5)
    c.drawPath(poly([(px, 1632), (px - 11, 1613), (px + 11, 1613)]), fill(col))
    barcode(c, 60, 1664, 210, 44, col); text(c, "48 ՆԱԽԱԳԻԾ  /  2300+ ՍԵՐԻԱ", 1020, 1684, "m", s, col, "r", track=tr)
    text(c, "2016-ԻՑ", 1020, 1716, "m", s, col, "r", track=tr)

# ---------- the shots: draw(c, f, t) with f global frame (float), t local 0..1
def s_hook(c, f, t):
    g = f; c.clear(K); e = inout((g - 2) / 15)
    r = 3000 * (1 - e) ** 2.2 + 150; rot = 140 * (1 - e); p = eq(540, 960, r, rot)
    c.drawPath(poly(p), fill(RD)); u = out((g - 13) / 8)
    if u > 0:
        for i, (x, y) in enumerate(p):
            ln(c, x, y - 1100 * u, x, y + 1100 * u, WH, 2, .8); ln(c, x - 1100 * u, y, x + 1100 * u, y, WH, 2, .8)
            c.drawCircle(x, y, 9 * u, fill(K)); c.drawCircle(x, y, 9 * u, line(WH, 3))
            text(c, f"X {x:.0f}  Y {y:.0f}", x + 16, y - 16, "m", 23, WH, a=u)
        c.drawCircle(540, 960, 150 * u, line(WH, 2)); c.drawCircle(540, 960, 330 * u, line(WH, 2, .6))
        for i in range(72): a = math.radians(i * 5); q = 330 * u; k = 22 if i % 6 == 0 else 10; ln(c, 540 + q * math.cos(a), 960 + q * math.sin(a), 540 + (q + k) * math.cos(a), 960 + (q + k) * math.sin(a), WH, 2, .8)
    hud(c, f, 1, "ԳԱՂԱՓԱՐ", WH, 1, t)

NODES = []
for q in LET:
    v = []
    for verb, pts in q: v.append([(p.x(), p.y()) for p in pts])
    NODES.append(v)
def s_anatomy(c, f, t):
    c.clear(WH); w = 900; m = lm(540, 960, w); k = w / LW
    for i in range(1, 12): ln(c, i * 90, 0, i * 90, H, G2, 1)
    for i in range(1, 22): ln(c, 0, i * 90 - 30, W, i * 90 - 30, G2, 1)
    x0, y0 = m(LX, LY); x1, y1 = m(LX + LW, LY + LH); u = out(t * 3)
    for y, l in ((y0, "A"), (y1, "D"), (m(0, 520)[1], "B"), (m(0, 585)[1], "C")): ln(c, 0, y, W * u, y, RD, 2); text(c, l, 24, y - 10, "m", 24, RD)
    for x in (x0, x1): ln(c, x, 420, x, 420 + 1080 * u, RD, 2)
    ln(c, x0, 470, x1, 470, K, 2); [c.drawPath(poly([(x, 470), (x + s * 20, 461), (x + s * 20, 479)]), fill(K)) for x, s in ((x0, 1), (x1, -1))]
    text(c, "1 X", 540, 452, "m", 26, K, "c"); ln(c, x0, 1450, x0 + 90, 1450, K, 2); text(c, "ԱԶԱՏ ԴԱՇՏ", x0, 1486, "m", 24, K, track=2)
    c.save(); on(c, 540, 960, w); fl = cl((t - .62) / .1)
    for i, q in enumerate(LET + [SCR]):
        e = cl(t * 2.1 - i * .045); p = line(K, 2 / k); me = skia.PathMeasure(q, False)
        while True:
            L = me.getLength()
            if L: seg = skia.Path(); me.getSegment(0, L * inout(e), seg, True); c.drawPath(seg, p)
            if not me.nextContour(): break
        if fl: c.drawPath(q, fill(K, fl))
    c.restore(); no = cl(1 - (t - .55) / .1)
    if no > 0:
        for i, v in enumerate(NODES):
            if t * 2.1 - i * .045 < .3: continue
            for pts in v[::2]:
                if len(pts) == 4:
                    a, b, cc, d = [m(*z) for z in pts]; ln(c, *a, *b, RD, 1.5, no); ln(c, *cc, *d, RD, 1.5, no); c.drawCircle(*b, 4, fill(RD, no)); c.drawCircle(*cc, 4, fill(RD, no))
                x, y = m(*pts[-1]); c.drawRect(skia.Rect.MakeXYWH(x - 5, y - 5, 10, 10), fill(WH, no)); c.drawRect(skia.Rect.MakeXYWH(x - 5, y - 5, 10, 10), line(K, 2, no))
    A = eq(540, 960, 150, 0); tripts(c, mixp(A, triat(540, 960, w), out(t * 3.2, 4)), RD, 3)
    hud(c, f, 2, "ՍՏՈՐԱԳՐՈՒԹՅՈՒՆ", K, 1, t)

LINES = ["1. ՆԵՐՔԻՆ. ՍԵՆՅԱԿ - ԳԻՇԵՐ", "", "Սեղանին դատարկ էջ է։", "Լամպը միակ լույսն է։", "", "        ՁԱՅՆ", "    Սկսենք։"]
def s_type(c, f, t):
    c.clear(skia.Color(240, 240, 238)); n = int(t * 1.15 * sum(map(len, LINES))); c.save(); c.translate(540, 960); c.rotate(-7); s = lerp(1.5, 1.12, out(t)); c.scale(s, s); c.translate(-470 + 90 * (1 - t), -300)
    ln(c, 60, -900, 60, 1500, RD, 2); x, y, yy = 100, 0, 0
    for l in LINES:
        q = l[:max(0, n)]; n -= len(l); random.seed(l)
        for i, ch in enumerate(q): c.drawString(ch, 100 + i * 34 + random.uniform(-.8, .8), y + random.uniform(-1.5, 1.5), font("t", 56), fill(K)); c.drawString(ch, 101 + i * 34, y, font("t", 56), fill(K, .85)); c.drawString(ch, 100 + i * 34, y + 1, font("t", 56), fill(K, .85))
        if q: x, yy = 100 + len(q) * 34, y
        y += 92
        if n <= 0: break
    c.drawPath(poly([(x + 14, yy - 48), (x + 14, yy + 10), (x + 62, yy - 19)]), fill(RD)); c.restore()
    hud(c, f, 3, "ՍՑԵՆԱՐ", K, 0, t)

def s_echo(c, f, t):
    c.clear(RD)
    for i in range(-1, 11):
        y = 100 + i * 190; d = 1 if i % 2 else -1; x = (d * 420 * t + i * 260) % 900
        for j in range(-2, 3): logo(c, x + j * 900, y, 800, WH if i != 4 else K, WH if i != 4 else K, 1 if i in (4,) else .95)
    hud(c, f, 5, "ՍԵՎԱԳԻՐ 1, 2, 3...", WH, 2, t)

# --- pictures in which the triangle plays a part; every one fits a 1080x1350 field, centre 540,675
def pic_drama(c, u, ink, bg):                          # a house cracks in two
    g = 34 * inout((u - .25) / .75)
    for sgn in (-1, 1):
        c.save(); c.translate(sgn * g, 0); c.rotate(sgn * 3.5 * inout((u - .25) / .75), 540, 1010)
        zig = [(540, 150), (556, 380), (520, 470), (565, 590), (515, 720), (560, 850), (530, 1010)]
        c.clipPath(poly(zig + [(540 + sgn * 900, 1010), (540 + sgn * 900, 150)]), skia.ClipOp.kIntersect, True)
        c.drawRect(skia.Rect.MakeLTRB(270, 560, 810, 1010), fill(ink)); tripts(c, [(540, 230), (190, 570), (890, 570)], RD)
        for x in (350, 620): c.drawRect(skia.Rect.MakeXYWH(x, 680, 110, 140), fill(bg)); ln(c, x + 55, 680, x + 55, 820, ink, 8); ln(c, x, 750, x + 110, 750, ink, 8)
        c.restore()
    ln(c, 0, 1010, W, 1010, ink, 6)
def pic_melo(c, u, ink, bg):                           # a love triangle
    p = eq(540, 730, 370, 6 * math.sin(u * 5)); c.drawPath(poly(p), line(RD, 46))
    for i, (x, y) in enumerate(p):
        s = back(cl(u * 4 - i * .5)); c.drawCircle(x, y, 118 * s, fill(ink)); c.drawPath(skia.Path().addArc(skia.Rect.MakeXYWH(x - 45, y - 30, 90, 80), 20 if i else 200, 140), line(bg, 9, cap=True))
        for d in (-32, 32): c.drawCircle(x + d, y - 24, 10 * s, fill(bg))
def pic_comedy(c, u, ink, bg):                         # a clown's hat; the face is an outline, the hair is curls
    c.save(); c.rotate(9 * math.sin(u * 9), 540, 1000)
    for d in (-1, 1):
        for x, y, r in ((235, 760, 62), (275, 850, 70), (240, 940, 58)): c.drawCircle(540 + d * x, y, r, fill(RD))
    c.drawCircle(540, 850, 240, fill(skia.Color(255, 255, 255))); c.drawCircle(540, 850, 240, line(ink if bg == WH else WH, 20)); k = K
    for d in (-1, 1): x = 540 + d * 92; ln(c, x, 765, x, 845, k, 12); ln(c, x - 34, 805, x + 34, 805, k, 12)
    c.drawPath(skia.Path().addArc(skia.Rect.MakeXYWH(405, 800, 270, 220), 15, 150), line(k, 18, cap=True)); c.drawCircle(540, 880, 48, fill(RD))
    tripts(c, [(540, 170), (365, 650), (715, 650)], RD); c.drawCircle(540, 165, 52, fill(ink)); [c.drawCircle(*q, 24, fill(ink)) for q in ((505, 480), (585, 560), (545, 370))]; c.restore()
def pic_detective(c, u, ink, bg):                      # a lamp and a man under it
    a = 7 * math.sin(u * 7); c.save(); c.rotate(a, 540, 0); tripts(c, [(540, 170), (110, 1080), (970, 1080)], RD); c.drawRect(skia.Rect.MakeLTRB(534, -600, 546, 130), fill(ink)); c.drawPath(poly([(470, 210), (610, 210), (565, 120), (515, 120)]), fill(ink)); c.restore()
    c.drawCircle(540, 690, 62, fill(bg)); c.drawPath(poly([(420, 1080), (440, 800), (500, 760), (580, 760), (640, 800), (660, 1080)]), fill(bg)); c.drawRect(skia.Rect.MakeLTRB(430, 640, 650, 662), fill(bg)); c.drawRect(skia.Rect.MakeLTRB(478, 575, 602, 650), fill(bg))
    ln(c, 0, 1080, W, 1080, ink, 6)
def pic_kids(c, u, ink, bg):                           # a paper boat
    y = 14 * math.sin(u * 8); c.save(); c.translate(0, y); c.rotate(5 * math.sin(u * 6), 540, 900)
    tripts(c, [(560, 210), (560, 790), (900, 790)], RD); c.drawPath(poly([(520, 330), (520, 790), (270, 790)]), fill(ink)); c.drawPath(poly([(200, 830), (880, 830), (770, 990), (310, 990)]), fill(ink)); c.restore()
    for j in range(3):
        q = skia.Path(); q.moveTo(-200 + 120 * u * (1 if j % 2 else -1), 1000 + j * 60)
        for i in range(12): q.rArcTo(60, 40, 0, skia.Path.kSmall_ArcSize, skia.PathDirection.kCCW, 120, 0)
        c.drawPath(q, line(ink, 9, cap=True))
def pic_history(c, u, ink, bg):                        # two peaks with contour lines
    c.drawCircle(300, 330 - 60 * u, 95, line(ink, 8))
    tripts(c, [(860, 560), (640, 1010), (1090, 1010)], ink); tripts(c, [(470, 260), (30, 1010), (910, 1010)], RD)
    c.drawPath(poly([(470, 260), (380, 413), (430, 390), (468, 440), (512, 385), (562, 416)]), fill(ink))
    for j in range(5): ln(c, 0, 1040 + j * j * 9 + j * 14, W, 1040 + j * j * 9 + j * 14, ink, 6 - j)
def pic_play(c, u, ink, bg): c.drawCircle(540, 675, 400, line(ink, 30)); tripts(c, eq(500, 675, 250, 90), RD, 24)
def pic_tree(c, u, ink, bg): c.drawRect(skia.Rect.MakeLTRB(500, 950, 580, 1120), fill(ink)); [tripts(c, [(540, 200 + i * 210), (330 - i * 60, 540 + i * 210), (750 + i * 60, 540 + i * 210)], RD if i == 1 else ink) for i in (2, 1, 0)]
def pic_tent(c, u, ink, bg): tripts(c, [(540, 300), (120, 1000), (960, 1000)], ink); tripts(c, [(540, 480), (400, 1000), (680, 1000)], RD); ln(c, 540, 300, 540, 200, ink, 12); ln(c, 40, 1000, 1040, 1000, ink, 10)
def pic_metro(c, u, ink, bg): tripts(c, [(540, 180), (250, 1080), (830, 1080)], ink); a = math.radians(26 * math.sin(u * 12)); ln(c, 540, 980, 540 + 740 * math.sin(a), 980 - 740 * math.cos(a), RD, 22); c.drawCircle(540 + 480 * math.sin(a), 980 - 480 * math.cos(a), 48, fill(RD))
def pic_pizza(c, u, ink, bg): tripts(c, [(540, 1130), (230, 330), (850, 330)], RD); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(190, 240, 890, 360), 60, 60), fill(ink)); [c.drawCircle(*q, 50, fill(ink)) for q in ((440, 500), (620, 560), (535, 780))]
def pic_i(c, u, ink, bg): tripts(c, eq(540, 340, 190, 10), RD, 20); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(450, 560, 630, 1120), 60, 60), fill(ink))
GEN = [("ԴՐԱՄԱ", pic_drama, WH, K), ("ՄԵԼՈԴՐԱՄԱ", pic_melo, K, WH), ("ԴԵՏԵԿՏԻՎ", pic_detective, WH, K), ("ԿՈՄԵԴԻԱ", pic_comedy, K, WH), ("ՊԱՏՄԱԿԱՆ", pic_history, WH, K), ("ՄԱՆԿԱԿԱՆ", pic_kids, K, WH)]
CELLS = [pic_i, pic_drama, pic_tree, pic_play, pic_comedy, pic_kids, pic_tent, pic_melo, pic_metro, pic_history, pic_pizza, pic_detective]
def s_grid(c, f, t):
    c.clear(K); g = t * 30; z = 1 + 2.6 * inout((g - 24) / 6) ** 2; w, h = 306, 306
    c.save(); c.translate(540, 900); c.scale(z, z); c.translate(-540 + (540 - 540 + 320) * inout((g - 24) / 6), -900 + 480 * inout((g - 24) / 6))
    for i, p in enumerate(CELLS):
        s = back(cl((g - i * 1.6) / 4)); cx, cy = 220 + (i % 3) * 320, 420 + (i // 3) * 320 + 0
        if s <= 0: continue
        bg, ink = ((WH, K), (K, WH))[(i % 3 + i // 3) % 2]; c.save(); c.translate(cx, cy); c.scale(s, s)
        c.clipRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h)); c.drawRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), fill(bg)); c.scale(.225, .225); c.translate(-540, -675); p(c, t * 1.5 + i * .3, ink, bg); c.restore()
        c.drawRect(skia.Rect.MakeXYWH(cx - w / 2, cy - h / 2, w, h), line(WH, 2)); 
    c.restore()
    if g < 24: text(c, "ՄԵԿ ԵՌԱՆԿՅՈՒՆԻ, 12 ԿՅԱՆՔ", 60, 1604, "m", 27, WH, track=2)
    hud(c, f, 6, "ԿԵՐՊԱՐՆԵՐ", WH, 2, t)
def s_genre(c, f, t):
    i = min(5, int(t * 6)); u = t * 6 - i; name, p, ink, bg = GEN[i]; c.clear(bg); z = 1.10 - .10 * out(u * 1.5, 4)
    if i % 2 == 0:
        for j in range(26): ln(c, 0, 250 + j * 52, W, 250 + j * 52, ink, 1, .22)
    else:
        for j in range(21): ln(c, j * 54, 230, j * 54, 1600, ink, 1, .22)
    c.save(); c.translate(540, 900); c.scale(z, z); c.translate(-540, -790); p(c, u, ink, bg); c.restore()
    s = fit(name, "b", 960, 430); y = 1590; c.save(); c.clipRect(skia.Rect.MakeLTRB(0, y - s * .74, W, y + 8)); text(c, name, 540, y + s * (1 - out(u * 4, 4)), "b", s, ink, "c"); c.restore()
    text(c, f"ԺԱՆՐ {i + 1}/6", 60, 268, "m", 27, RD, track=2); hud(c, f, 7, "ԺԱՆՐ", ink, 3, 1)

def s_leader(c, f, t):
    g = t * 30; i = min(2, int(g / 10)); u = g / 10 - i; c.clear(WH if i % 2 == 0 else skia.Color(232, 232, 232)); random.seed(int(f)); jx, jy = random.uniform(-5, 5), random.uniform(-7, 7); c.save(); c.translate(jx, jy)
    path = skia.Path(); path.moveTo(540, 900); path.arcTo(skia.Rect.MakeXYWH(-1200, -840, 3480, 3480), -90, 360 * min(u, .999), False); path.close(); c.drawPath(path, fill(K, .16))
    ln(c, -20, 900, W + 20, 900, K, 4); ln(c, 540, -20, 540, H + 20, K, 4)
    for r in (330, 400): c.drawCircle(540, 900, r, line(K, 8))
    a = math.radians(-90 + 360 * u); ln(c, 540, 900, 540 + 1500 * math.cos(a), 900 + 1500 * math.sin(a), RD, 8)
    text(c, str(3 - i), 540, 900 + 210, "b", 600, K, "c"); tripts(c, eq(540 + 400 * math.cos(a), 900 + 400 * math.sin(a), 44, 360 * u), RD); c.restore()
    for _ in range(5): x = random.randint(0, W); ln(c, x, 0, x + random.randint(-6, 6), H, K, random.choice((1, 1, 2)), .5)
    for _ in range(14): x, y = random.randint(0, W), random.randint(0, H); c.drawCircle(x, y, random.uniform(1, 6), fill(K, .8))
    hud(c, f, 9, "ՊՐՈԵԿՑԻԱ", K, 0, 1)

def s_edit(c, f, t):
    c.clear(skia.Color(12, 12, 12)); c.save(); c.clipRect(skia.Rect.MakeLTRB(60, 280, 1020, 860)); c.drawRect(skia.Rect.MakeLTRB(60, 280, 1020, 860), fill(WH if t < .5 else RD)); logo(c, 540, 570, 760, K if t < .5 else WH, RD if t < .5 else WH); c.restore()
    c.drawRect(skia.Rect.MakeLTRB(60, 280, 1020, 860), line(WH, 2)); c.drawRect(skia.Rect.MakeLTRB(108, 309, 972, 831), line(G1, 1)); text(c, f"00:00:{int(f) // 30:02d}:{int(f) % 30:02d}", 540, 1000, "b", 128, WH, "c")
    x0 = -900 * t; r = random.Random(3)
    for tr, y, h in ((0, 1060, 84), (1, 1156, 84), (2, 1252, 130), (3, 1394, 130)):
        text(c, ("V2", "V1", "A1", "A2")[tr], 60, y + 50, "m", 24, G2); c.save(); c.clipRect(skia.Rect.MakeLTRB(120, y, 1020, y + h)); x = x0 + 120
        while x < 1100:
            w = r.randint(90, 330)
            if tr < 2:
                if tr or r.random() < .6: c.drawRect(skia.Rect.MakeXYWH(x, y, w - 6, h), fill((WH, G1, G2)[r.randint(0, 2)])); (c.save(), c.clipRect(skia.Rect.MakeXYWH(x, y, w - 12, h)), text(c, TITLES[r.randint(0, 47)], x + 12, y + 50, "m", 22, RD if tr == 0 else K), c.restore())
            else:
                c.drawRect(skia.Rect.MakeXYWH(x, y, w - 6, h), line(G1, 2))
                for k in range(0, w - 12, 7): a = h * .46 * abs(math.sin(k * .21) * math.sin(k * .047 + w)) * r.uniform(.5, 1); ln(c, x + k + 4, y + h / 2 - a, x + k + 4, y + h / 2 + a, WH, 3)
            x += w
        c.restore()
    ln(c, 540, 1030, 540, 1560, RD, 5); c.drawPath(poly([(540, 1062), (508, 1016), (572, 1016)]), fill(RD)); hud(c, f, 11, "ՄՈՆՏԱԺ", WH, 2, 1)

def s_numbers(c, f, t):
    i = min(2, int(t * 3)); u = t * 3 - i; c.clear((K, RD, WH)[i]); ink = (WH, WH, K)[i]
    for j in range(2):
        c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 240, W, 1600)); off = (f * (5 + j * 5)) % (48 * 34)
        for k in range(100):
            y = 240 + k * 34 - off
            if 220 < y < 1640: text(c, f"{k % 48 + 1:02d}  {TITLES[k % 48]}", 60 + j * 510, y, "m", 23, ink, a=.42)
        c.restore()
    s, lab = (("48", "ՆԱԽԱԳԻԾ"), ("2300+", "ՍԵՐԻԱ"), ("80000+", "ԷՋ ՍՑԵՆԱՐ"))[i]; z = fit(s, "b", 960, 980); base = 960 + z * .35; hh = z * .7
    c.drawRect(skia.Rect.MakeLTRB(0, base - hh - 36, W, base + 110), fill((K, RD, WH)[i])); x = 540 - tw(s, "b", z) / 2
    for k, ch in enumerate(s):
        w = font("b", z).measureText(ch); c.save(); c.clipRect(skia.Rect.MakeLTRB(x - 9, base - hh - 14, x + w + 9, base + 14)); r = 1 - out(u * 1.9 - k * .10, 4)
        if ch == "+": text(c, ch, x, base + r * hh * 1.2, "b", z, ink if i else RD)
        else:
            q = r * 7; d = int(ch); n = int(q); fr = q - n
            for m in (0, 1): text(c, str((d - n - m) % 10), x, base + (fr - m) * hh * 1.12, "b", z, ink)
        c.restore(); x += w
    ln(c, 60, base - hh - 36, 1020, base - hh - 36, ink, 3); ln(c, 60, base + 110, 1020, base + 110, ink, 3); text(c, lab, 60, base + 82, "m", 48, ink, track=4); tripts(c, eq(985, base + 66, 28, 90), RD if i != 1 else WH); hud(c, f, 12, "ԹՎԵՐ", ink, 2, 1)

@lru_cache(1)
def bigmask():
    s = skia.Surface(1500, 540); c = s.getCanvas(); c.clear(K); logo(c, 750, 270, 1380, WH, None); a = s.toarray()[..., 0]; a = cv2.dilate(a, np.ones((3, 3), np.uint8)).astype(np.float32) / 255
    return cv2.GaussianBlur(a, (0, 0), 2)
def s_half(c, f, t):
    inv = t >= .5; c.clear(WH if inv else K); ink = K if inv else WH; M = bigmask(); g = 14; e = inout(t * 1.9); big = math.exp(lerp(math.log(6000), math.log(1000), e)); cx = lerp(1500, 540, e); k = 1380 / big; a, b = skia.Path(), skia.Path()
    for j in range(17, 116):
        for i in range(78):
            x, y = i * g + (g / 2 if j % 2 else 0), j * g; u, v = 750 + (x - cx) * k, 270 + (y - 900) * k
            m = M[int(v), int(u)] if 0 <= v < 540 and 0 <= u < 1500 else 0; wob = .5 + .5 * math.sin(x * .012 + y * .009 - f * .45); r = 1.3 + 1.7 * wob + 8.6 * min(1, m * 1.6); q = eq(x, y, r, 60 * j + f * 6 * (1 - m)); (b if m < .12 and wob > .93 else a).addPath(poly(q))
    c.drawPath(a, fill(ink)); c.drawPath(b, fill(RD)); hud(c, f, 13, "ՏՊԱԳՐՈՒԹՅՈՒՆ", ink, 2, 1)

def s_house(c, f, t):
    c.clear(skia.Color(8, 8, 8)); e = inout(t * 1.3); z = 9 * (1 - e) + 1 if e < 1 else 1; z = math.exp(math.log(11) * (1 - e)); c.save(); c.translate(540, 900); c.scale(z, z); c.translate(-532, -893); r = random.Random(11); cols, rows = 17, 25
    for j in range(rows):
        ln(c, -40, 268 + j * 52, W + 40, 268 + j * 52, skia.Color(38, 38, 38), 3)
        for i in range(cols):
            x, y = 38 + i * 60, 278 + j * 52; px, py = (i - 3.6) / 10.4, (j - 12) / 9.; tri = px >= 0 and px <= 1 and abs(py) <= (1 - px); d = r.random(); lit = t * 1.6 - .45 - d * .55 > 0; amb = r.random()
            col = RD if tri and lit else (WH if amb < .10 and not tri else skia.Color(26, 26, 26)); hero = i == 8 and j == 11
            if hero and not (tri and lit): col = WH
            c.drawRect(skia.Rect.MakeXYWH(x, y, 28, 32), fill(col))
            if hero:
                c.save(); c.clipRect(skia.Rect.MakeXYWH(x, y, 28, 32)); c.drawCircle(x + 11, y + 15, 3.6, fill(K)); c.drawPath(poly([(x + 4, y + 32), (x + 6, y + 21), (x + 11, y + 18.5), (x + 16, y + 21), (x + 22, y + 26), (x + 21, y + 28), (x + 16, y + 26.5), (x + 17, y + 32)]), fill(K)); c.drawRect(skia.Rect.MakeXYWH(x, y + 28, 28, 1.4), fill(K)); tripts(c, [(x + 22.5, y + 12), (x + 18.5, y + 18), (x + 26.5, y + 18)], RD); ln(c, x + 22.5, y + 18, x + 22.5, y + 28, K, .8); c.restore()
            c.drawRect(skia.Rect.MakeXYWH(x + 13.2, y, 1.6, 32), fill(skia.Color(8, 8, 8), .9))
    c.restore(); hud(c, f, 14, "ԵԹԵՐ", WH, 2, 1)

HOP = [(0, 1), (5, 3), (10, 5), (15, 7), (20, 9)]
def s_final(c, f, t):
    g = f - 465; c.clear(K); w = 860; m = lm(540, 900, w); T = triat(540, 900, w); tx, ty = cen(T); land = 30
    tops = [(LET[0].getBounds().left() + 60, LY + 18), (560, 500), (640, 440), (715, 440), (776, 511)]; hop = [m(*q) for q in tops]; hop[-1] = (tx, ty); start = (540, 150)
    seq = [(-1, start), (6, hop[0]), (12, hop[1]), (18, hop[2]), (24, hop[3]), (land, hop[4])]; pos, sc, rot = hop[-1], 1., 0.
    for (a, p), (b, q) in zip(seq, seq[1:]):
        if a <= g < b: u = (g - a) / (b - a); pos = (lerp(p[0], q[0], u), lerp(p[1], q[1], u) - 230 * u * (1 - u) * (1 if a >= 0 else 0) * 1.6); sc = lerp(3.6, 1.0, cl(g / land)); rot = -720 * g / land
    z = 1.; dv = cl((g - 78) / 11)
    c.save()
    if dv > 0: z = math.exp(math.log(150) * dv ** 1.6); q = inout(dv); c.translate(lerp(tx, 540, q), lerp(ty, 960, q)); c.scale(z, z); c.translate(-tx, -ty)
    x = pos[0] if g < land else 9999; edge = x + 40 if g >= 6 else 0
    c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 0, edge if g < land else W, H)); logo(c, 540, 900, w, WH, None); c.restore()
    if g < land: c.save(); c.translate(*pos); c.rotate(rot); c.scale(sc, sc); tripts(c, [(a - tx, b - ty) for a, b in T], RD, 3); c.restore()
    else:
        s = 1 + .9 * math.exp(-(g - land) * .35) * math.cos((g - land) * .9); c.save(); c.translate(tx, ty); c.scale(s, s); c.translate(-tx, -ty); tripts(c, T, RD, 3); c.restore()
        u = out((g - land) / 9, 4); a = cl(1 - dv * 3)
        if a > 0:
            for r in (90, 210, 460, 900): c.drawCircle(tx, ty, r * u, line(WH, 2, .55 * a * (1 - r / 1300)))
            ln(c, tx, ty - 24, tx, ty - 24 - 560 * u, RD, 2, a); ln(c, tx + 24, ty, tx + 24 + 500 * u, ty, RD, 2, a); x0, y0 = m(LX, LY); x1, y1 = m(LX + LW, LY + LH)
            for (px, py, sx, sy) in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)): o = 34 + 40 * (1 - u); ln(c, px - sx * o, py - sy * o, px - sx * o + sx * 44, py - sy * o, WH, 3, a); ln(c, px - sx * o, py - sy * o, px - sx * o, py - sy * o + sy * 44, WH, 3, a)
            q = "maghakianscripts.com"; text(c, q[:int(len(q) * cl((g - land - 5) / 12))], 60, 1230, "m", 44, WH, a=a)
            for i, l in enumerate(("ԳԱՂԱՓԱՐ", "ՍՑԵՆԱՐ", "ՆԿԱՐԱՀԱՆՈՒՄ", "ՄՈՆՏԱԺ", "ԵԹԵՐ")):
                b = cl((g - land - 6 - i * 2) / 3) * a; ln(c, 60, 1290 + i * 48, 60 + 960 * b, 1290 + i * 48, WH, 1.5, .5 * a); text(c, f"{i + 1}", 60, 1326 + i * 48, "m", 25, RD, a=b); text(c, l, 120, 1326 + i * 48, "m", 25, WH, track=3, a=b)
    c.restore()
    if dv < .5: hud(c, f, 16, "ՏՈՒՆ", WH, 2, 1)
    if g >= 89: c.clear(RD)

# ---------- 3D shots, flashes, timeline
@lru_cache(8)
def r3(n, i): return cv2.resize(cv2.cvtColor(cv2.imread(str(R3 / f"{n}-{i:02d}.png")), cv2.COLOR_BGR2RGB), (W, H), interpolation=cv2.INTER_LANCZOS4)
def s3(name, n, stage):
    def d(c, f, t): c.drawImage(skia.Image.fromarray(np.dstack([r3(name, min(29, int(t * 30 + 1e-4))), np.full((H, W), 255, np.uint8)]).copy(order="C"), colorType=skia.kRGBA_8888_ColorType), 0, 0); hud(c, f, n, stage, WH, 1 if n == 10 else 2, 1)
    return d
CUT = [(0, s_hook), (30, s_anatomy), (60, s_type), (75, s3("storm", 4, "80 000+ ԷՋ")), (105, s_echo), (120, s_grid), (150, s_genre), (240, s3("clap", 8, "ՆԿԱՐԱՀԱՆՈՒՄ")), (270, s_leader),
       (300, s3("stage", 10, "ԲԵՄ")), (330, s_edit), (360, s_numbers), (390, s_half), (420, s_house), (450, None), (465, s_final), (N, None)]
FL = [24, 158, 256, 315, 402]                              # all dark, so the burst does not strobe
SUB = {s_hook: 4, s_echo: 4, s_final: 4, s_house: 3, s_edit: 2, s_genre: 2, s_grid: 6, s_numbers: 3}
def shot(f):
    for (a, d), (b, _) in zip(CUT, CUT[1:]):
        if a <= f < b: return a, b, d
def raw(f):
    a, b, d = shot(f); n = 12 if f > 542 or 420 <= f < 440 else SUB.get(d, 1); acc = None
    for k in range(n):
        g = min(f + .55 * k / n, b - 1e-3); s = skia.Surface(W, H); c = s.getCanvas(); d(c, g, (g - a) / (b - a)); x = s.toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3].astype(np.float32); acc = x if acc is None else acc + x
    return acc / n
def tear(x, f, amt):                                   # the picture slips in horizontal bands
    r = random.Random(int(f) * 7); y = 0; o = x.copy()
    while y < H: h = r.randint(12, 190); o[y:y + h] = np.roll(x[y:y + h], int(r.gauss(0, amt)), axis=1) if r.random() < .6 else x[y:y + h]; y += h
    return o
rng = np.random.default_rng(3); GR = [cv2.GaussianBlur(rng.normal(0, 1, (H, W)).astype(np.float32), (0, 0), .7)[..., None] * 9 for _ in range(6)]
def frame(f):
    if 450 <= f < 465:
        i = (f - 450) // 3; x = raw(FL[i])
        x = tear(x, f, 60)
    else: x = raw(f)
    a, b, d = shot(f)
    if d is s_edit and (f - a) % 15 in (0, 1, 2, 9, 10): x = tear(x, f, 70)
    if d in (s_echo, s_half) and f - a < 3 or f in (75, 240, 300): x = tear(x, f, 45)
    m = x.mean(2, keepdims=True) / 255; g = GR[f % 6] * (1.2 - m * .75) * np.clip(m * 14, .12, 1)
    if f in (0, N - 1): g = g * .5
    return np.clip(x + g, 0, 255).astype(np.uint8)

if __name__ == "__main__":
    O = Path(sys.argv[2]); O.mkdir(parents=True, exist_ok=True); mode = sys.argv[3] if len(sys.argv) > 3 else "sheet"
    if mode == "sheet":
        L = [int(v) for v in sys.argv[4].split(",")]; cols = int(sys.argv[5]) if len(sys.argv) > 5 else 8; w = int(sys.argv[6]) if len(sys.argv) > 6 else 300; h = w * 16 // 9
        S = np.full(((len(L) + cols - 1) // cols * (h + 8), cols * (w + 8), 3), 90, np.uint8)
        for i, f in enumerate(L):
            try: S[i // cols * (h + 8):][:h, i % cols * (w + 8):][:, :w] = cv2.resize(frame(f), (w, h), interpolation=cv2.INTER_AREA)
            except Exception as e:
                if "resize" not in str(e) and "cvtColor" not in str(e): raise
        cv2.imwrite(str(O / "sheet2.png"), S[..., ::-1])
    else:                                              # part A B of the film, lossless, so parts can run side by side
        A, B = int(sys.argv[4]), int(sys.argv[5]); p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-c:v", "libx264rgb", "-crf", "0", "-preset", "ultrafast", str(O / f"part-{A:03d}.mkv")], stdin=subprocess.PIPE)
        for f in range(A, B): p.stdin.write(frame(f).tobytes())
        p.stdin.close(); assert p.wait() == 0
