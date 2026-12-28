"""Logo film v5 "one triangle, everything we do". 1005 frames, 20 shots, 30 fps, 120 BPM (beat = 15 frames).
GAYANE=<folder with XB.otf, SB.otf, Reg.otf> python film5.py <renders3d> <out> sheet a,b,c [cols] [width] | part A B        Sound and mp4: film5_audio.py. Shared drawing tools: film2.py"""
import math, os, random, sys
from functools import lru_cache
from pathlib import Path
import cv2, numpy as np, skia
import film2 as A
from film2 import (W, H, K, WH, RD, G1, G2, cl, lerp, out, inout, back, fill, line, text, tw, fit, poly, ln, cross, logo, tripts, triat, lm, cen, eq, LET, LX, LY, LW, LH, barcode, tear)
N = 1005; A.N = N; FF = Path(__file__).resolve().parents[3] / "fonts/files"
for k, n in dict(S="SerifXC", s="SerifXCThin", B="SerifBlack", X="SansXC", P="Pix").items(): A.TF[k] = skia.Typeface.MakeFromFile(str(FF / f"{n}.ttf"))
SHOTS = 20
# GAA Gayane by Gayane Andreasyan (Tigran's file from fonter.am, all rights reserved, so it is not in this public repo). Without it: the free Noto cuts.
GY = Path(os.environ.get("GAYANE", "")); HAS = bool(os.environ.get("GAYANE")) and (GY / "XB.otf").exists()
if HAS:
    for k, n in dict(S="XB", X="XB", B="XB", P="SB", b="XB", s="Reg", m="SB", r="SB").items(): A.TF[k] = skia.Typeface.MakeFromFile(str(GY / f"{n}.otf"))

def low(s):                                            # labels in sentence case
    s = s[:1] + s[1:].lower() if s.upper() == s else s
    for a, b in (("«օտարը»", "«Օտարը»"), ("երևան", "Երևան"), ("ai ", "AI ")): s = s.replace(a, b)
    return "AI" + s[2:] if s.lower().startswith("ai ") else s
def hud(c, f, n, stage, col, mode=0, t=0.):            # one line above, one line below, nothing else
    text(c, "Maghakian Scripts", 60, 158, "m", 32, col); text(c, f"{n} / {SHOTS}", 1020, 158, "m", 32, col, "r")
    px = 60 + 960 * f / N; ln(c, 60, 1628, 1020, 1628, col, 2, .3); ln(c, 60, 1628, px, 1628, col, 6)
    text(c, low(stage), 60, 1684, "m", 32, col); text(c, "Երևան, 2016-ից", 1020, 1684, "m", 32, col, "r")
A.hud = lambda c, f, n, stage, col, mode=0, t=0.: hud(c, f, {14: 19, 3: 4}.get(n, n), "ՄԵԿ ՎԱՌ ՊԱՏՈՒՀԱՆԻՑ՝ ԵԹԵՐ" if n == 14 else stage, col, 0, t)
TITLES = [t.split(" / ")[0].replace("«", "").replace("»", "") for t in A.TITLES]
def big(c, t, k, w, x, y, col, al="l", sy=1., a=1.):  # a line fitted to width w; y = baseline
    s = fit(t, k, w); c.save(); c.translate(x, y); c.scale(1, sy); text(c, t, 0, 0, k, s, col, al, a=a); c.restore(); return s
CAP = -A.font("S", 1000).getBounds([A.font("S", 1000).textToGlyphs("Մ")[0]])[0].top() / 1000   # cap height of the headline face
@lru_cache(12)
def r4(n, i): return cv2.resize(cv2.cvtColor(cv2.imread(str(A.R3 / f"{n}-{i:02d}.png")), cv2.COLOR_BGR2RGB), (W, H), interpolation=cv2.INTER_LANCZOS4)
def s3(name, n, stage, cnt, col=WH, mode=1):
    def d(c, f, t): c.drawImage(skia.Image.fromarray(np.dstack([r4(name, min(cnt - 1, int(t * cnt + 1e-4))), np.full((H, W), 255, np.uint8)]).copy(order="C"), colorType=skia.kRGBA_8888_ColorType), 0, 0); hud(c, f, n, stage, col, mode, 1)
    return d

STEPS = [("ԳԱՂԱՓԱՐ", K, WH), ("ՍՑԵՆԱՐ", WH, K), ("ՆԿԱՐԱՀԱՆՈՒՄ", RD, WH), ("ՓՈՍՏՓՐՈԴԱՔՇՆ", K, WH)]
def stack(c, w, x, y, wd, h, ink):                       # the word once solid, then as outlines until the band is full
    z = fit(w, "S", wd); cap = z * CAP; st = cap * 1.24; k = 0; yy = y + 34 + cap
    while yy - cap < y + h:
        if k == 0: text(c, w, x, yy, "S", z, ink)
        else: text(c, w, x, yy, "S", z, ink, paint=line(ink, 2.5, .95))
        yy += st; k += 1
def s_pipe(c, f, t):                                   # an accordion: the active stage takes the room, the others fold
    c.clear(K); g = t * 75; y0, y1 = 200, 1590; wt = []
    for i in range(4):
        a = out((g - i * 15) / 7, 4) if i else 1.; b = 1 - inout((g - (i + 1) * 15) / 7) if i < 3 else 1.; wt.append(lerp(.001 + a * (.16 + 1.0 * b), 1., inout((g - 58) / 8)))
    tot = sum(wt); y = y0
    for (w, bg, ink), q in zip(STEPS, wt):
        h = (y1 - y0) * q / tot; c.save(); c.clipRect(skia.Rect.MakeLTRB(0, y, W, y + h + 1)); c.clear(bg); stack(c, w, 60, y, 960, h, ink); c.restore(); y += h
    hud(c, f, 11, "ԳԱՂԱՓԱՐԻՑ ՄԻՆՉԵՎ ՓՈՍՏՓՐՈԴԱՔՇՆ", WH, 1, 1)
def s_pack(c, f, t):                                   # one triangle holds the four stages; it is too big for the frame
    c.clear(RD); z = back(t * 2.6, 1.2); e = out(t * 2.2, 4); cx, cy, R = 690, 800, 620
    for i in range(1, 5): c.drawPath(poly(eq(cx, cy, (R + i * 90 * e) * z, 0)), line(WH, 2, .6 - i * .1))
    tripts(c, eq(cx, cy, R * z, 0), WH, 6)
    for i, l in enumerate(("Գաղափար", "Սցենար", "Նկարահանում", "Փոստփրոդաքշն")): a = cl((t - .12 - i * .06) / .08); text(c, l, cx, 760 + i * 92, "S", (50, 62, 70, 78)[i], RD if i % 2 == 0 else K, "c", a=a)
    u = 1 - out(t * 2.6, 4); c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 1130, W, 1610)); text(c, "Ամբողջական", 60, 1340 + 300 * u, "S", fit("Ամբողջական", "S", 960), WH); text(c, "փաթեթ", 60, 1530 + 400 * u, "s", 210, WH); c.restore(); hud(c, f, 12, "ՄԵԿ ԹԻՄ", WH, 1, 1)
def s_two(c, f, t):                                    # two ways to work: the triangle is the slope between them
    c.clear(K); e = out(t * 2.4, 4); k = lerp(-700, 0, e); c.drawPath(poly([(0, 1180 + k), (W, 700 - k), (W, H), (0, H)]), fill(WH)); c.drawPath(poly([(0, 1180 + k), (W, 700 - k), (W, 712 - k), (0, 1192 + k)]), fill(RD))
    u = out((t - .08) * 3, 4); c.save(); c.translate(-W * (1 - u), 0); text(c, "Աութսորս", 60, 470, "S", fit("Աութսորս", "S", 960), WH); text(c, "Միանում ենք ձեր նախագծին", 60, 580, "s", 58, WH); text(c, "ցանկացած փուլից", 60, 650, "s", 58, WH); c.restore()
    u = out((t - .30) * 3, 4); c.save(); c.translate(W * (1 - u), 0); text(c, "Պատվեր", 1020, 1440, "S", fit("Պատվեր", "S", 960), K, "r"); text(c, "Ստեղծում ենք զրոյից", 1020, 1560, "s", 58, K, "r"); c.restore()
    z = back((t - .22) * 4); tripts(c, eq(540, 940, 150 * z, -24 + 6 * math.sin(f * .35)), RD, 10); hudmix(c, f, 13, "ԱՇԽԱՏԱՆՔԻ ՁԵՎԸ")
def hudmix(c, f, n, s): c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 0, W, 1000)); hud(c, f, n, s, WH, 1); c.restore(); c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 1000, W, H)); hud(c, f, n, s, K, 1); c.restore()

@lru_cache(1)
def cloud():                                           # points on a triangle and on the letters AI, plus noise to start from
    r = np.random.default_rng(5); n = 7200
    def pts(draw):
        s = skia.Surface(W, H); c = s.getCanvas(); c.clear(K); draw(c); m = s.toarray()[..., 0] > 128; ys, xs = np.nonzero(m); q = r.integers(0, len(xs), n); return np.stack([xs[q], ys[q]], 1).astype(np.float32) + r.uniform(-2, 2, (n, 2))
    a = pts(lambda c: c.drawPath(poly(eq(540, 860, 430, 0)), fill(WH))); b = pts(lambda c: big(c, "AI", "S", 940, 540, 1210, WH, "c", 1.0)); a = a[np.lexsort((a[:, 1], a[:, 0]))]; b = b[np.lexsort((b[:, 1], b[:, 0]))]
    return np.stack([r.uniform(-200, W + 200, n), r.uniform(0, H, n)], 1).astype(np.float32), a, b, r.uniform(0, 1, n), r.uniform(0, 6.28, n)
def s_ai(c, f, t):
    c.clear(K); p0, a, b, d, ph = cloud(); g = t * 45
    e1 = np.clip((g - d * 6) / 9, 0, 1); e1 = 1 - (1 - e1) ** 3; e2 = np.clip((g - 14 - d * 6) / 9, 0, 1); e2 = e2 * e2 * (3 - 2 * e2)
    sw = (np.sin(e1 * math.pi) + np.sin(e2 * math.pi))[:, None] * 90; P = p0 + (a - p0) * e1[:, None]; P = P + (b - P) * e2[:, None] + np.stack([np.cos(ph + g * .16), np.sin(ph + g * .16)], 1) * sw
    red, wh = skia.Path(), skia.Path(); R = 5 + 4 * d
    for (x, y), r, q, z in zip(P, R, d, ph): (red if q < .16 else wh).addPath(poly([(x, y - r), (x - r, y + r * .8), (x + r, y + r * .8)]))
    c.drawPath(wh, fill(WH)); c.drawPath(red, fill(RD)); a = out((g - 22) / 8, 4)
    if g > 22: c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 1270, W, 1600)); text(c, "Վիդեո և պատկեր", 60, 1410 + 200 * (1 - a), "S", fit("Վիդեո և պատկեր", "S", 960), WH); text(c, "արհեստական բանականությամբ", 60, 1510 + 260 * (1 - a), "s", fit("արհեստական բանականությամբ", "s", 960), WH); c.restore()
    hud(c, f, 14, "AI ԱՐՏԱԴՐՈՒԹՅՈՒՆ", WH, 1)

def roll(c, s, x, base, z, u, ink, k0=0):                # digits that roll like a counter and stop
    hh = z * CAP
    for k, ch in enumerate(s):
        w = A.font("S", z).measureText(ch); c.save(); c.clipRect(skia.Rect.MakeLTRB(x - 9, base - hh - 14, x + w + 9, base + 14)); q = (1 - out(u * 1.9 - (k + k0) * .08, 4)) * 6; n = int(q); fr = q - n
        for m in (0, 1): text(c, str((int(ch) - n - m) % 10), x, base + (fr - m) * hh * 1.16, "S", z, ink)
        c.restore(); x += w
def s_numbers(c, f, t):
    i = min(1, int(t * 2)); u = t * 2 - i
    if i == 0:                                         # 50 stands on the ground line, its titles above it
        c.clear(K); z = fit("50", "S", 990); base = 1535; top = base - z * CAP
        for j in range(2):
            for k in range(13): text(c, TITLES[(k + j * 13 + 6) % len(TITLES)], 60 + j * 520, 250 + k * 44 - 60 * u, "m", min(31, fit(TITLES[(k + j * 13 + 6) % len(TITLES)], "m", 470)), WH, a=.5 * cl((250 + k * 44 - 60 * u - 200) / 40) * cl((top - 190 - (250 + k * 44 - 60 * u)) / 40))
        text(c, "նախագիծ", 60, top - 60, "S", 150, RD); roll(c, "50", 42, base, z, u, WH); hud(c, f, 17, "ԹՎԵՐ", WH, 1); return
    c.clear(RD); z = 520 / CAP; hh = z * CAP; roll(c, "23", 50, 235 + hh, z, u, WH); roll(c, "00", 50, 235 + 2 * hh + 46, z * tw("23", "S", 100) / tw("00", "S", 100), u, WH, 2)
    text(c, "+", 1024, 235 + 2 * hh + 10, "S", 330, K, "r", a=cl(u * 5 - 1)); text(c, "սերիա", 60, 1535, "S", 190, K); hud(c, f, 17, "ԹՎԵՐ", WH, 1)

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
            for i, l in enumerate(SERV): b = cl((g - land - 3 - i * 2.5) / 4); y = 1130 + i * 84; ln(c, 60, y - 60, 60 + 960 * b, y - 60, WH, 1.5, .5 * a); text(c, str(i + 1), 60, y + 6, "S", 40, RD, a=a * b); text(c, l, 120, y + 6, "S", min(56, fit(l, "S", 895)), WH, a=a * b)
            b = cl((g - land - 14) / 4); ln(c, 60, 1130 + 4 * 84 - 60, 60 + 960 * b, 1130 + 4 * 84 - 60, WH, 1.5, .5 * a); text(c, "maghakianscripts.com", 60, 1548, "S", 62, WH, a=a * b); tripts(c, eq(985, 1524, 26, 90), RD, 0, a * b)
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
    col = ZS[i][3]; al = (1 - cl((u - (.62, .50, .45, .62, .62)[i]) / .15)) * cl(u / .08 + (i == 0)); y = (480, 420, 392, 480, 480)[i]
    if al > 0: v = 1 - out(u * 4, 4); c.save(); c.clipRect(R_(0, 200, W, 610)); text(c, ZS[i][2], 60, y + 300 * v, "S", min(345, fit(ZS[i][2], "S", 960)), col, a=al); c.restore()
    hud(c, f, 16, "ՄԵԿ ՊԱՏՄՈՒԹՅՈՒՆ, ԲՈԼՈՐ ԷԿՐԱՆՆԵՐԸ", K if i == 2 and u < .75 else WH, 1)

def img3(c, name, cnt, t): c.drawImage(skia.Image.fromarray(np.dstack([r4(name, min(cnt - 1, int(t * cnt + 1e-4))), np.full((H, W), 255, np.uint8)]).copy(order="C"), colorType=skia.kRGBA_8888_ColorType), 0, 0)
def behind(c, name, cnt, t, light, draw, r=9):           # flat type printed on the wall behind the objects, with a clean edge round them
    im = r4(name, min(cnt - 1, int(t * cnt + 1e-4))); f_ = im.astype(np.float32); mx, mn = f_.max(2), f_.min(2)
    obj = ((mx < 92) | (mx - mn > 70)) if light else (mx > 120); obj = cv2.morphologyEx(obj.astype(np.uint8) * 255, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); ed = cv2.GaussianBlur(cv2.dilate(obj, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1,) * 2)), (3, 3), 0)
    s = skia.Surface(W, H); q = s.getCanvas(); q.clear(skia.Color(0, 0, 0, 0)); draw(q); T = s.toarray(colorType=skia.kRGBA_8888_ColorType).astype(np.float32); a = T[..., 3:] / 255 * (1 - ed[..., None] / 255.)
    shade = np.clip(f_.mean(2, keepdims=True) / 245, 0, 1) if light else 1.; o = f_ * (1 - a) + T[..., :3] * shade * a
    c.drawImage(skia.Image.fromarray(np.dstack([o.clip(0, 255).astype(np.uint8), np.full((H, W), 255, np.uint8)]).copy(order="C"), colorType=skia.kRGBA_8888_ColorType), 0, 0)
def s_domino(c, f, t):                                 # the count runs as the tiles fall: 1 idea, 99 episodes
    n = max(1, int(round(99 * inout((t - .06) / .82)))); z = fit("99", "S", 1000)
    def d(q): text(q, f"{n:02d}", 540, 1535, "S", z, K, "c")
    behind(c, "domino", 23, t, 1, d, 11); u = 1 - out((t - .02) * 5, 4); c.save(); c.clipRect(R_(0, 200, W, 560)); text(c, "Մեկ", 60, 330 + 260 * u, "S", 130, K); text(c, "գաղափար,", 60, 425 + 300 * u, "s", 88, K); c.restore()
    if t > .74: u = 1 - out((t - .74) * 7, 4); c.save(); c.clipRect(R_(0, 440, W, 620)); text(c, "99 սերիա", 60, 520 + 150 * u, "s", 88, RD); c.restore()
    hud(c, f, 7, "2017, «Օտարը», առաջին սերիալը", K, 1)
def s_tower(c, f, t):
    e = out(t / .72, 1.7); v = int(round(80000 * e, -2)); l = f"{v:,}".replace(",", " ") + ("+" if e > .98 else ""); z = fit("80 000+", "S", 960)
    behind(c, "tower", 23, t, 0, lambda q: text(q, l, 60, 235 + z * CAP, "S", z, RD), 7); y0 = 235 + z * CAP; text(c, "էջ", 60, y0 + 190, "S", 170, WH); text(c, "սցենար", 60, y0 + 325, "s", 96, WH)
    top, bot = 420, 1572; y = lerp(bot, top, e); ln(c, 900, bot, 900, max(y, y0 + 166), WH, 3); ln(c, 876, bot, 924, bot, WH, 3)
    for i in range(1, 8): yy = lerp(bot, top, i / 8); (yy > max(y, y0 + 166)) and ln(c, 884, yy, 916, yy, WH, 3)
    yl = max(y0 + 140, y - 26); text(c, f"{e * 8:.0f} մ", 1020, yl, "S", 68, WH, "r"); e > .98 and text(c, "մոտ", 1020, yl - 66, "s", 48, WH, "r"); hud(c, f, 18, "ԹՂԹԻ ՏԵՍՔՈՎ", WH, 1)

GEN = [("drama", WH), ("melo", WH), ("comedy", K), ("history", WH), ("family", WH), ("kids", WH)]
def s_window(c, f, t):                                 # the story starts here: 2016, one lit window
    img3(c, "window", 15, t); z = fit("2016", "S", 980); u = 1 - out(t * 4, 4); c.save(); c.clipRect(R_(0, 1535 - z * CAP - 20, W, 1560)); text(c, "2016", 50, 1535 + 360 * u, "S", z, WH); c.restore(); hud(c, f, 3, "ԵՐԵՎԱՆ, ՄԵԿ ՎԱՌ ՊԱՏՈՒՀԱՆ", WH, 1)
TYPED = (("Ներքին։ Սենյակ։ Գիշեր", "s", 74, 330), ("Սեղանին", "S", 226, 640), ("դատարկ", "S", 226, 900), ("էջ է։", "S", 226, 1160))
def s_type(c, f, t):                                   # the first lines of a script, typed as a poster
    c.clear(skia.Color(240, 240, 238)); n = int(4 + t * 1.25 * sum(len(q[0]) for q in TYPED)); x = y = 60
    for l, k, z, yy in TYPED:
        q = l[:max(0, n)]; n -= len(l)
        if q: text(c, q, 60, yy, k, min(z, fit(l, k, 960)), K); x, y, h = 60 + tw(q, k, min(z, fit(l, k, 960))), yy, z * .62
        if n <= 0: break
    c.drawPath(poly([(x + 22, y - h), (x + 22, y), (x + 22 + h * .86, y - h / 2)]), fill(RD)); hud(c, f, 4, "ՍՑԵՆԱՐ", K, 1)
def s_book(c, f, t):
    img3(c, "book", 30, t); u = 1 - out((t - .1) * 3, 4); z = fit("ԳՐՔԵՐ", "S", 960); c.save(); c.clipRect(R_(0, 200, W, 520)); text(c, "ԳՐՔԵՐ", 60, 235 + z * CAP + 300 * u, "S", z, WH); c.restore(); hud(c, f, 15, "ՀՐԱՏԱՐԱԿՉՈՒԹՅՈՒՆ", WH, 1)
CUT = [(0, A.s_hook), (30, A.s_anatomy), (60, s_window), (90, s_type), (105, s3("storm", 5, "80 000+ ԷՋ", 30)), (135, s3("strings", 6, "ԹՂԹԻ ՎՐԱ ՆՐԱՆՔ ԿԵՆԴԱՆԱՆՈՒՄ ԵՆ", 23, K)), (180, s_domino)] + [(225 + i * 30, s3(n, 8, f"ԺԱՆՐ {i + 1}/6", 15, c)) for i, (n, c) in enumerate(GEN)] + [
       (405, s3("duo", 9, "ՄԱՏԻՏԻՑ ՄԻՆՉԵՎ ԿԱԴՐ", 15)), (435, s3("slate", 10, "ՆԿԱՐԱՀԱՆՈՒՄ ԵՆՔ", 15, K)), (465, s_pipe), (540, s_pack), (570, s_two), (615, s_ai), (660, s_book),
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
        cv2.imwrite(str(O / "sheet5.png"), S[..., ::-1])
    else:
        a, b = int(sys.argv[4]), int(sys.argv[5]); p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-c:v", "libx264rgb", "-crf", "0", "-preset", "ultrafast", str(O / f"part-{a:03d}.mkv")], stdin=subprocess.PIPE)
        for f in range(a, b): p.stdin.write(frame(f).tobytes())
        p.stdin.close(); assert p.wait() == 0
