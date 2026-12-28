"""Logo film v4 "one triangle, everything we do". 1005 frames, 20 shots, 30 fps, 120 BPM (beat = 15 frames).
python film4.py <renders3d> <out> sheet a,b,c [cols] [width] | part A B        Sound and mp4: film4_audio.py. Shared drawing tools: film2.py"""
import math, random, sys
from functools import lru_cache
from pathlib import Path
import cv2, numpy as np, skia
import film2 as A
from film2 import (W, H, K, WH, RD, G1, G2, cl, lerp, out, inout, back, fill, line, text, tw, fit, poly, ln, cross, logo, tripts, triat, lm, cen, eq, LET, LX, LY, LW, LH, barcode, tear)
N = 1005; A.N = N; FF = Path(__file__).resolve().parents[3] / "fonts/files"
for k, n in dict(S="SerifXC", s="SerifXCThin", B="SerifBlack", X="SansXC", P="Pix").items(): A.TF[k] = skia.Typeface.MakeFromFile(str(FF / f"{n}.ttf"))
SHOTS = 20

def hud(c, f, n, stage, col, mode=0, t=0.):            # small type, lines and marks: top, sides, bottom
    F = int(f); tr = 2.2; ln(c, 60, 176, 1020, 176, col, 2)
    text(c, "MAGHAKIAN SCRIPTS", 60, 156, "m", 23, col, track=tr); text(c, f"00:00:{F // 30:02d}:{F % 30:02d}", 1020, 156, "m", 23, col, "r", track=tr)
    text(c, stage, 60, 214, "m", 23, col, track=tr); text(c, f"{n:02d} / {SHOTS}", 1020, 214, "m", 23, col, "r", track=tr)
    if mode == 0:
        for i in range(21): ln(c, 1020 - (26 if i % 5 == 0 else 13), 420 + i * 48, 1020, 420 + i * 48, col, 2, .8)
        yy = 420 + 960 * ((F % 60) / 60); c.drawPath(poly([(982, yy), (964, yy - 9), (964, yy + 9)]), fill(col))
        for x in (60, 1020):
            for y in (300, 1560): cross(c, x, y, 11, col)
    ln(c, 60, 1640, 1020, 1640, col, 2, .45); px = 60 + 960 * f / N; ln(c, 60, 1640, px, 1640, col, 5); c.drawPath(poly([(px, 1632), (px - 11, 1613), (px + 11, 1613)]), fill(col))
    barcode(c, 60, 1664, 210, 44, col); text(c, "50 ՆԱԽԱԳԻԾ  /  2300+ ՍԵՐԻԱ", 1020, 1684, "m", 23, col, "r", track=tr); text(c, "ԵՐԵՎԱՆ, 2016-ԻՑ", 1020, 1716, "m", 23, col, "r", track=tr)
A.hud = lambda c, f, n, stage, col, mode=0, t=0.: hud(c, f, {14: 19, 3: 4}.get(n, n), "ՄԵԿ ՎԱՌ ՊԱՏՈՒՀԱՆԻՑ՝ ԵԹԵՐ" if n == 14 else stage, col, 0, t)
TITLES = [t.split(" / ")[0].replace("«", "").replace("»", "") for t in A.TITLES]
def big(c, t, k, w, x, y, col, al="l", sy=1., a=1.):  # a line fitted to width w; y = baseline
    s = fit(t, k, w); c.save(); c.translate(x, y); c.scale(1, sy); text(c, t, 0, 0, k, s, col, al, a=a); c.restore(); return s
@lru_cache(12)
def r4(n, i): return cv2.resize(cv2.cvtColor(cv2.imread(str(A.R3 / f"{n}-{i:02d}.png")), cv2.COLOR_BGR2RGB), (W, H), interpolation=cv2.INTER_LANCZOS4)
def s3(name, n, stage, cnt, col=WH, mode=1):
    def d(c, f, t): c.drawImage(skia.Image.fromarray(np.dstack([r4(name, min(cnt - 1, int(t * cnt + 1e-4))), np.full((H, W), 255, np.uint8)]).copy(order="C"), colorType=skia.kRGBA_8888_ColorType), 0, 0); hud(c, f, n, stage, col, mode, 1)
    return d

STEPS = [("ԳԱՂԱՓԱՐ", K, WH), ("ՍՑԵՆԱՐ", WH, K), ("ՆԿԱՐԱՀԱՆՈՒՄ", RD, WH), ("ՓՈՍՏՓՐՈԴԱՔՇՆ", K, WH)]
def s_pipe(c, f, t):                                   # an accordion: the active stage takes the room, the others fold
    c.clear(K); g = t * 75; y0, y1 = 240, 1600; wt = []
    for i in range(4):
        a = out((g - i * 15) / 7, 4) if i else 1.; b = 1 - inout((g - (i + 1) * 15) / 7) if i < 3 else 1.
        hold = inout((g - 58) / 8); wt.append(lerp(.001 + a * (.16 + 1.0 * b), 1., hold))
    tot = sum(wt); y = y0
    for (w, bg, ink), q in zip(STEPS, wt):
        h = (y1 - y0) * q / tot; c.drawRect(skia.Rect.MakeLTRB(0, y, W, y + h + 1), fill(bg)); i = [s[0] for s in STEPS].index(w)
        if h > 26:
            c.save(); c.clipRect(skia.Rect.MakeLTRB(0, y, W, y + h)); s = fit(w, "b", 930); cap = s * .70; sy = max(.05, (h - 74) / cap) if h > 110 else max(.05, (h - 20) / cap)
            big(c, w, "b", 930, 60, y + h - (18 if h > 110 else 10), ink, sy=sy)
            if h > 110: text(c, f"{i + 1}", 60, y + 38, "m", 26, RD if bg != RD else WH); ln(c, 96, y + 29, 1020, y + 29, ink, 2, .6)
            c.restore()
        y += h
    m = min(3, g / 15); hud(c, f, 11, "ԳԱՂԱՓԱՐԻՑ ՄԻՆՉԵՎ ՓՈՍՏՓՐՈԴԱՔՇՆ", WH, 1, 1)
def s_pack(c, f, t):                                   # everything in one box, drawn as a dieline that folds shut around the triangle
    c.clear(RD); e = out(t * 2.2, 4); T = eq(540, 640, 300 * back(t * 2.6), 0)
    for i in range(7): c.drawPath(poly(eq(540, 640, 300 + i * 78 * e, 0)), line(WH, 2, .75 - i * .1))
    tripts(c, T, WH, 6)
    for i, l in enumerate(("ԳԱՂԱՓԱՐ", "ՍՑԵՆԱՐ", "ՆԿԱՐԱՀԱՆՈՒՄ", "ՓՈՍՏՓՐՈԴԱՔՇՆ")): a = cl((t - .15 - i * .07) / .08); text(c, l, 540, 662 + i * 34, "m", (15, 20, 24, 26)[i], RD, "c", track=1.5, a=a)
    u = 1 - out(t * 2.4, 4); c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 900, W, 1335)); big(c, "Ամբողջական", "S", 960, 540, 1240 + 330 * u, WH, "c", 1.25); c.restore()
    c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 1290, W, 1610)); big(c, "փաթեթ", "s", 600, 540, 1500 + 300 * u, WH, "c", 1.1); c.restore(); hud(c, f, 12, "ՄԵԿ ԹԻՄ", WH, 1, 1)
def s_two(c, f, t):                                    # two ways to work: the triangle is the slope between them
    c.clear(K); e = out(t * 2.4, 4); k = lerp(-700, 0, e); c.drawPath(poly([(0, 1180 + k), (W, 700 - k), (W, H), (0, H)]), fill(WH)); c.drawPath(poly([(0, 1180 + k), (W, 700 - k), (W, 712 - k), (0, 1192 + k)]), fill(RD))
    u = out((t - .08) * 3, 4); c.save(); c.translate(-W * (1 - u), 0); big(c, "Աութսորս", "S", 900, 60, 560, WH, sy=1.25)
    text(c, "Միանում ենք ձեր նախագծին", 60, 660, "m", 36, WH); text(c, "ցանկացած փուլից", 60, 710, "m", 36, WH); c.restore()
    u = out((t - .30) * 3, 4); c.save(); c.translate(W * (1 - u), 0); big(c, "Պատվեր", "S", 900, 1020, 1400, K, "r", 1.25); text(c, "Ստեղծում ենք զրոյից", 1020, 1545, "m", 36, K, "r"); c.restore()
    z = back((t - .22) * 4); m = 940; tripts(c, eq(540, m, 120 * z, -24 + 6 * math.sin(f * .35)), RD, 10); hudmix(c, f, 13, "ԱՇԽԱՏԱՆՔԻ ՁԵՎԸ")
def hudmix(c, f, n, s): c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 0, W, 1000)); hud(c, f, n, s, WH, 1); c.restore(); c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 1000, W, H)); hud(c, f, n, s, K, 1); c.restore()

@lru_cache(1)
def cloud():                                           # points on a triangle and on the letters AI, plus noise to start from
    r = np.random.default_rng(5); n = 5200
    def pts(draw):
        s = skia.Surface(W, H); c = s.getCanvas(); c.clear(K); draw(c); m = s.toarray()[..., 0] > 128; ys, xs = np.nonzero(m); q = r.integers(0, len(xs), n); return np.stack([xs[q], ys[q]], 1).astype(np.float32) + r.uniform(-2, 2, (n, 2))
    a = pts(lambda c: c.drawPath(poly(eq(540, 860, 430, 0)), fill(WH))); b = pts(lambda c: big(c, "AI", "X", 860, 540, 1130, WH, "c", 1.0)); a = a[np.lexsort((a[:, 1], a[:, 0]))]; b = b[np.lexsort((b[:, 1], b[:, 0]))]
    return np.stack([r.uniform(-200, W + 200, n), r.uniform(0, H, n)], 1).astype(np.float32), a, b, r.uniform(0, 1, n), r.uniform(0, 6.28, n)
def s_ai(c, f, t):
    c.clear(K); p0, a, b, d, ph = cloud(); g = t * 45
    e1 = np.clip((g - d * 6) / 9, 0, 1); e1 = 1 - (1 - e1) ** 3; e2 = np.clip((g - 14 - d * 6) / 9, 0, 1); e2 = e2 * e2 * (3 - 2 * e2)
    sw = (np.sin(e1 * math.pi) + np.sin(e2 * math.pi))[:, None] * 90; P = p0 + (a - p0) * e1[:, None]; P = P + (b - P) * e2[:, None] + np.stack([np.cos(ph + g * .16), np.sin(ph + g * .16)], 1) * sw
    red, wh = skia.Path(), skia.Path(); R = 5 + 4 * d
    for (x, y), r, q, z in zip(P, R, d, ph): (red if q < .16 else wh).addPath(poly([(x, y - r), (x - r, y + r * .8), (x + r, y + r * .8)]))
    c.drawPath(wh, fill(WH)); c.drawPath(red, fill(RD)); lab = "Վիդեո և պատկեր արհեստական բանականությամբ"
    if g > 24: n = int((g - 24) * 4); s = fit(lab, "P", 960); text(c, lab[:n], 60, 1350, "P", s, WH); ln(c, 60, 1384, 60 + 960 * cl((g - 24) / 12), 1384, RD, 4)
    hud(c, f, 14, "AI ԱՐՏԱԴՐՈՒԹՅՈՒՆ", WH, 1)

def s_numbers(c, f, t):
    i = min(1, int(t * 2)); u = t * 2 - i; bg, ink = ((K, WH), (RD, WH), (WH, K))[i]; c.clear(bg); s, lab = (("50", "նախագիծ"), ("2300+", "սերիա"), ("80000+", "էջ սցենար"))[i]
    for j in range(2):
        off = (f * (5 + j * 5)) % (48 * 36)
        for k in range(100):
            y = 250 + k * 36 - off
            if 262 < y < 1600: text(c, TITLES[k % 48], 60 + j * 510, y, "m", 23, ink, a=.34)
    sy = (1.0, 1.55, 1.75)[i]; z = min(1100, fit(s, "S", 960)); hh = z * .714 * sy; base = 960 + hh / 2 - 50; c.drawRect(skia.Rect.MakeLTRB(0, base - hh - 50, W, base + 170), fill(bg)); x = 540 - tw(s, "S", z) / 2
    for k, ch in enumerate(s):
        w = A.font("S", z).measureText(ch); c.save(); c.clipRect(skia.Rect.MakeLTRB(x - 9, base - hh - 16, x + w + 9, base + 18)); r = 1 - out(u * 1.9 - k * .10, 4); q = r * 6; n = int(q); fr = q - n
        for m in ((0, 1) if ch != "+" else (0,)): c.save(); c.translate(x, base + (fr - m) * hh * 1.14); c.scale(1, sy); text(c, ch if ch == "+" else str((int(ch) - n - m) % 10), 0, 0, "S", z, RD if ch == "+" and i != 1 else ink); c.restore()
        c.restore(); x += w
    ln(c, 60, base - hh - 50, 1020, base - hh - 50, ink, 3); ln(c, 60, base + 170, 1020, base + 170, ink, 3); text(c, lab, 60, base + 128, "s", 112, ink); tripts(c, eq(975, base + 95, 40, 90), RD if i != 1 else WH); hud(c, f, 17, "ԹՎԵՐ", ink, 1)

SERV = ["Սցենար", "Նկարահանում, փոստփրոդաքշն", "AI վիդեո և պատկեր", "Գրքեր"]
def s_final(c, f, t):
    g = f - 900; c.clear(K); w = 860; cy = 760; m = lm(540, cy, w); T = triat(540, cy, w); tx, ty = cen(T); land = 30
    hop = [m(*q) for q in ((LET[0].getBounds().left() + 60, LY + 18), (560, 500), (640, 440), (715, 440))] + [(tx, ty)]; seq = [(-1, (540, 150)), (6, hop[0]), (12, hop[1]), (18, hop[2]), (24, hop[3]), (land, hop[4])]; pos = hop[-1]; sc = lerp(3.6, 1, cl(g / land)); rot = -720 * g / land
    for (a, p), (b, q) in zip(seq, seq[1:]):
        if a <= g < b: u = (g - a) / (b - a); pos = (lerp(p[0], q[0], u), lerp(p[1], q[1], u) - 368 * u * (1 - u) * (a >= 0))
    dv = cl((g - 93) / 11); c.save()
    if dv > 0: z = math.exp(math.log(150) * dv ** 1.6); q = inout(dv); c.translate(lerp(tx, 540, q), lerp(ty, 960, q)); c.scale(z, z); c.translate(-tx, -ty)
    c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 0, (pos[0] + 40 if g >= 6 else 0) if g < land else W, H)); logo(c, 540, cy, w, WH, None); c.restore()
    if g < land: c.save(); c.translate(*pos); c.rotate(rot); c.scale(sc, sc); tripts(c, [(a - tx, b - ty) for a, b in T], RD, 3); c.restore()
    else:
        s = 1 + .9 * math.exp(-(g - land) * .35) * math.cos((g - land) * .9); c.save(); c.translate(tx, ty); c.scale(s, s); c.translate(-tx, -ty); tripts(c, T, RD, 3); c.restore(); u = out((g - land) / 9, 4); a = cl(1 - dv * 3)
        if a > 0:
            for r in (90, 210, 460): c.drawCircle(tx, ty, r * u, line(WH, 2, .4 * a * (1 - r / 900)))
            for i, l in enumerate(SERV): b = cl((g - land - 3 - i * 2.5) / 4); y = 1130 + i * 84; ln(c, 60, y - 60, 60 + 960 * b, y - 60, WH, 1.5, .5 * a); text(c, str(i + 1), 60, y, "m", 26, RD, a=a * b); text(c, l, 120, y + 4, "S", 54, WH, a=a * b)
            b = cl((g - land - 14) / 4); ln(c, 60, 1130 + 4 * 84 - 60, 60 + 960 * b, 1130 + 4 * 84 - 60, WH, 1.5, .5 * a); text(c, "maghakianscripts.com", 60, 1540, "m", 50, WH, a=a * b); tripts(c, eq(985, 1524, 26, 90), RD, 0, a * b)
    c.restore()
    if dv < .5: hud(c, f, 20, "ԳԱՂԱՓԱՐԻՑ ՄԻՆՉԵՎ ԵԹԵՐ", WH, 1)
    if g >= 104: c.clear(RD)

# ---------- one story on every screen: each picture holds the next one inside its own screen
R_ = skia.Rect.MakeLTRB; DK = skia.Color(22, 22, 22)
def z_cinema(c):
    c.drawRect(R_(-3000, -3000, 4000, 5000), fill(K)); c.drawPath(poly([(540, -200), (140, 560), (940, 560)]), fill(WH, .07))
    for s in (-1, 1):
        for i in range(12): x = 540 + s * (490 + i * 62); c.drawRect(R_(x - 27, -3000, x + 27, 1330), fill(RD)); c.drawRect(R_(x + 8, -3000, x + 27, 1330), fill(K, .35))
    r = random.Random(3)
    for j in range(5):
        for i in range(-14, 22):
            x, y, q = 40 + i * 118 + (j % 2) * 59, 1230 + j * 115, 40 + j * 4; col = RD if (i, j) == (5, 1) else skia.Color(*(38 + j * 13,) * 3); c.drawCircle(x, y, q, fill(col)); c.drawRRect(skia.RRect.MakeRectXY(R_(x - q * 1.35, y + q * .8, x + q * 1.35, y + 260), 34, 34), fill(col))
def z_tv(c):
    c.drawRect(R_(-3000, -3000, 4000, 5000), fill(RD)); c.drawRect(R_(-3000, 1210, 4000, 5000), fill(K)); c.drawRect(R_(150, 1070, 930, 1130), fill(WH)); [c.drawRect(R_(x, 1130, x + 22, 1215), fill(WH)) for x in (200, 858)]
    ln(c, 350, 560, 200, 330, K, 9); ln(c, 730, 560, 880, 330, K, 9); c.drawRRect(skia.RRect.MakeRectXY(R_(170, 540, 910, 1072), 30, 30), fill(K))
    c.drawRRect(skia.RRect.MakeRectXY(R_(110, 1420, 970, 1900), 70, 70), fill(DK)); c.drawRRect(skia.RRect.MakeRectXY(R_(30, 1500, 210, 1900), 60, 60), fill(G1)); c.drawRRect(skia.RRect.MakeRectXY(R_(870, 1500, 1050, 1900), 60, 60), fill(G1))
    for x, y, q in ((390, 1370, 78), (680, 1385, 70)): c.drawCircle(x, y, q, fill(WH)); c.drawRRect(skia.RRect.MakeRectXY(R_(x - q * 1.4, y + q * .85, x + q * 1.4, y + 170), 50, 50), fill(WH))
    c.drawRRect(skia.RRect.MakeRectXY(R_(110, 1500, 970, 2300), 70, 70), fill(skia.Color(60, 60, 60)))
def z_phone(c):
    c.drawRect(R_(-3000, -3000, 4000, 5000), fill(WH)); c.drawPath(poly([(330, 1130), (860, 1080), (1010, 1500), (1010, 4000), (250, 4000), (250, 1420)]), fill(RD)); c.drawRRect(skia.RRect.MakeRectXY(R_(318, 430, 762, 1290), 62, 62), fill(K))
    for i in range(4): c.drawRRect(skia.RRect.MakeRectXY(R_(690, 760 + i * 118, 850, 856 + i * 118), 48, 48), fill(RD)); c.drawRRect(skia.RRect.MakeRectXY(R_(694, 772 + i * 118, 742, 844 + i * 118), 24, 24), fill(WH))
    c.drawPath(poly([(250, 1500), (270, 1000), (330, 900), (372, 940), (352, 1500)]), fill(RD))
def z_stage(c):
    c.drawRect(R_(-3000, -3000, 4000, 5000), fill(K)); c.drawRect(R_(150, 480, 930, 1230), fill(skia.Color(46, 46, 46))); c.drawPath(poly([(540, 430), (190, 1230), (890, 1230)]), fill(WH, .16))
    for s in (-1, 1):
        for i in range(9): x = 540 + s * (345 + i * 74); c.drawPath(poly([(x - 34, 400), (x + 34, 400), (x + 40, 1230), (x - 40, 1230)]), fill(RD)); c.drawPath(poly([(x + 10, 400), (x + 34, 400), (x + 40, 1230), (x + 12, 1230)]), fill(K, .32))
    for i in range(-6, 15): c.drawCircle(40 + i * 100, 420, 62, fill(RD)); c.drawCircle(40 + i * 100, 420, 62, line(K, 3, .5))
    c.drawRect(R_(-3000, 330, 4000, 420), fill(RD)); c.drawRect(R_(-3000, 1230, 4000, 1300), fill(WH)); c.drawRect(R_(-3000, 1300, 4000, 5000), fill(DK))
    for x in range(-60, 1200, 150): c.drawPath(poly([(x, 1360), (x + 34, 1300), (x + 68, 1360)]), fill(WH))
def z_book(c):
    c.drawRect(R_(-3000, -3000, 4000, 5000), fill(RD)); c.drawPath(poly([(40, 560), (540, 620), (1040, 560), (1040, 1310), (540, 1370), (40, 1310)]), fill(K)); c.drawPath(poly([(64, 540), (540, 604), (540, 1346), (64, 1284)]), fill(WH)); c.drawPath(poly([(1016, 540), (540, 604), (540, 1346), (1016, 1284)]), fill(skia.Color(232, 232, 232)))
    for i in range(11): w = (380, 350, 372, 300, 366, 340, 378, 210, 360, 372, 250)[i]; y = 680 + i * 50; ln(c, 110, y - 2 - 40 * .9 + 36, 110 + w, y + w * .13 - 2, K, 7)
    ln(c, 540, 604, 540, 1346, K, 3, .5)
ZS = [(z_cinema, (175, 560, 905, 1010), "Կինո", WH), (z_tv, (198, 566, 882, 1046), "Սերիալ", WH), (z_phone, (338, 452, 742, 1268), "Հեռախոս", K), (z_stage, (330, 640, 750, 1226), "Բեմ", WH), (z_book, (590, 760, 966, 1130), "Գիրք", WH)]
def s_zoom(c, f, t):
    q = min(4.999, t * 5); i = int(q); u = q - i; e = cl((u - .34) / .66); e = e * e * (3 - 2 * e) if i < 4 else inout((u - .2) / .8)
    def nest(k, depth):                                # picture k, with k+1 inside its screen
        fn, (x0, y0, x1, y1), _, _ = ZS[k]; fn(c); c.save(); c.clipRect(R_(x0, y0, x1, y1))
        if k < 4 and depth: z = min((x1 - x0) / W, (y1 - y0) / H); c.translate((x0 + x1) / 2, (y0 + y1) / 2); c.scale(z, z); c.translate(-540, -960); nest(k + 1, depth - 1)
        elif k == 4: c.drawRect(R_(x0, y0, x1, y1), fill(K)); tripts(c, eq((x0 + x1) / 2, (y0 + y1) / 2 + 14, 108, 0), RD)
        c.restore()
    x0, y0, x1, y1 = ZS[i][1]; z = min((x1 - x0) / W, (y1 - y0) / H) if i < 4 else .19; s = math.exp(math.log(1 / z) * e); a = (x0 + x1) / 2, (y0 + y1) / 2; b = inout(e) if i < 4 else e
    # the fixed point of the zoom keeps the path straight
    cx, cy = lerp(540, a[0], 1 if e else 0), lerp(960, a[1], 1 if e else 0); w = (s - 1) / (1 / z - 1); c.save(); c.translate(lerp(a[0], 540, w), lerp(a[1], 960, w)); c.scale(s, s); c.translate(-a[0], -a[1]); nest(i, 3); c.restore()
    col = ZS[i][3]; al = (1 - cl((u - .62) / .2)) * cl(u / .08 + (i == 0)); y = 408
    if al > 0: v = 1 - out(u * 4, 4); c.save(); c.clipRect(R_(0, 232, W, 480)); text(c, ZS[i][2], 60, y + 190 * v, "S", min(214, fit(ZS[i][2], "S", 900)), col, a=al); c.restore()
    hud(c, f, 16, "ՄԵԿ ՊԱՏՄՈՒԹՅՈՒՆ, ԲՈԼՈՐ ԷԿՐԱՆՆԵՐԸ", K if i == 2 and u < .75 else WH, 1)

def img3(c, name, cnt, t): c.drawImage(skia.Image.fromarray(np.dstack([r4(name, min(cnt - 1, int(t * cnt + 1e-4))), np.full((H, W), 255, np.uint8)]).copy(order="C"), colorType=skia.kRGBA_8888_ColorType), 0, 0)
def s_domino(c, f, t):
    img3(c, "domino", 23, t)
    for j, (l, k) in enumerate((("Մեկ", "s"), ("գաղափար", "S"))): u = 1 - out((t - .02 - j * .05) * 5, 4); c.save(); c.clipRect(R_(0, 240 + j * 130, W, 400 + j * 130 + 20)); text(c, l, 60, 370 + j * 130 + 170 * u, k, 132 if j == 0 else 90, K); c.restore()
    for j, (l, k) in enumerate((("99", "S"), ("սերիա", "s"))): u = 1 - out((t - .70 - j * .05) * 6, 4); c.save(); c.clipRect(R_(0, 1310 + j * 170, W, 1476 + j * 140)); text(c, l, 60, (1465 + 112 * j) + 170 * u, k, 190 if j == 0 else 120, RD if j == 0 else K); c.restore()
    hud(c, f, 7, "2017, «ՕՏԱՐԸ», ԱՌԱՋԻՆ ՍԵՐԻԱԼԸ", K, 1)
def s_tower(c, f, t):
    img3(c, "tower", 23, t); e = out(t / .72, 1.7); top, bot = 420, 1572; y = lerp(bot, top, e); ln(c, 900, bot, 900, y, WH, 3); ln(c, 876, bot, 924, bot, WH, 3); ln(c, 876, y, 924, y, WH, 3)
    for i in range(1, 8): yy = lerp(bot, top, i / 8); (yy > y) and ln(c, 888, yy, 912, yy, WH, 2)
    text(c, f"{e * 8:.0f} մ" if e < .98 else "մոտ 8 մ", 1020, max(300, y - 26), "S", 78 if e < .98 else 64, WH, "r"); v = int(round(80000 * e, -2)); text(c, f"{v:,}".replace(",", " ") + ("+" if e > .98 else ""), 60, 366, "S", 134, WH); text(c, "էջ սցենար", 60, 456, "s", 80, WH); text(c, "1.75 մ", 132, 1240, "m", 26, RD); hud(c, f, 18, "ԹՂԹԻ ՏԵՍՔՈՎ", WH, 1)

GEN = [("drama", WH), ("melo", WH), ("comedy", K), ("history", WH), ("family", WH), ("kids", K)]
def s_window(c, f, t):                                 # the story starts here: 2016, one lit window
    img3(c, "window", 15, t); u = 1 - out(t * 4, 4); c.save(); c.clipRect(R_(0, 1330, W, 1620)); text(c, "2016", 54, 1590 + 290 * u, "S", 330, WH); c.restore(); hud(c, f, 3, "ԵՐԵՎԱՆ, ՄԵԿ ՎԱՌ ՊԱՏՈՒՀԱՆ", WH, 1)
CUT = [(0, A.s_hook), (30, A.s_anatomy), (60, s_window), (90, A.s_type), (105, s3("storm", 5, "80 000+ ԷՋ", 30)), (135, s3("strings", 6, "ԹՂԹԻ ՎՐԱ ՆՐԱՆՔ ԿԵՆԴԱՆԱՆՈՒՄ ԵՆ", 23, K)), (180, s_domino)] + [(225 + i * 30, s3(n, 8, f"ԺԱՆՐ {i + 1}/6", 15, c)) for i, (n, c) in enumerate(GEN)] + [
       (405, s3("duo", 9, "ՄԵԿԸ ԳՐՈՒՄ Է, ՄՅՈՒՍԸ՝ ԱՐՏԱԴՐՈՒՄ", 15, K)), (435, s3("clap", 10, "ՆԿԱՐԱՀԱՆՈՒՄ", 30)), (465, s_pipe), (540, s_pack), (570, s_two), (615, s_ai), (660, s3("book", 15, "ՀՐԱՏԱՐԱԿՉՈՒԹՅՈՒՆ", 30)),
       (720, s_zoom), (795, s_numbers), (825, s_tower), (870, lambda c, f, t: A.s_house(c, f, t)), (900, s_final), (N, None)]
def frame(f):
    for (a, d), (b, _) in zip(CUT, CUT[1:]):
        if a <= f < b: break
    flat = {A.s_hook: 4, s_final: 12 if f > 992 else 4, s_pipe: 3, s_numbers: 3, s_two: 3, s_pack: 3, s_zoom: 3}.get(d, 6 if 870 <= f < 900 else 1); acc = None
    for k in range(flat):
        g = min(f + .55 * k / flat, b - 1e-3); s = skia.Surface(W, H); c = s.getCanvas(); d(c, g, (g - a) / (b - a)); x = s.toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3].astype(np.float32); acc = x if acc is None else acc + x
    x = acc / flat
    if f in (105, 106, 435, 615, 616, 870): x = tear(x, f, 45)
    m = x.mean(2, keepdims=True) / 255; g = A.GR[f % 6] * (1.1 - m * .75) * np.clip(m * 14, .12, 1) * (.5 if f in (0, N - 1) else .8); return np.clip(x + g, 0, 255).astype(np.uint8)

if __name__ == "__main__":
    import subprocess
    O = Path(sys.argv[2]); O.mkdir(parents=True, exist_ok=True)
    if sys.argv[3] == "sheet":
        L = [int(v) for v in sys.argv[4].split(",")]; cols = int(sys.argv[5]) if len(sys.argv) > 5 else 8; w = int(sys.argv[6]) if len(sys.argv) > 6 else 300; h = w * 16 // 9; S = np.full(((len(L) + cols - 1) // cols * (h + 8), cols * (w + 8), 3), 90, np.uint8)
        for i, f in enumerate(L): S[i // cols * (h + 8):][:h, i % cols * (w + 8):][:, :w] = cv2.resize(frame(f), (w, h), interpolation=cv2.INTER_AREA)
        cv2.imwrite(str(O / "sheet4.png"), S[..., ::-1])
    else:
        a, b = int(sys.argv[4]), int(sys.argv[5]); p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-c:v", "libx264rgb", "-crf", "0", "-preset", "ultrafast", str(O / f"part-{a:03d}.mkv")], stdin=subprocess.PIPE)
        for f in range(a, b): p.stdin.write(frame(f).tobytes())
        p.stdin.close(); assert p.wait() == 0
