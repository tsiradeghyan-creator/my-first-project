"""Reel 2 v2 — «Գաղափարից մինչև եթեր». 93.612 BPM, Epic Symphonic Dubstep (SoundFlakes, CC BY 4.0).
Footage: Blokada trailer, Bekorner teaser, Mi gexecik or anons (YouTube) + Ani Maghakyan Instagram."""
import math, io, os
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter
import cairosvg
from engine import *
B = BEAT
STEPS = 10


def bg(color):
    return Image.new("RGBA", (W, H), color + (255,))


def footage(name, t, z0=1.0, z1=1.06, dur=3.0, dk=0.0, cx=0.5, cy=0.5):
    a = clip(name).at(t)
    a = zoom(a, z0 + (z1 - z0) * e_inout(t / dur), cx, cy)
    if dk: a = darken(a, dk)
    return to_cv(a)


def card_from(arr, w, h, radius=22, border=0):
    im = Image.fromarray(cv2.resize(arr, (w, h), interpolation=cv2.INTER_AREA)).convert("RGBA")
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], radius=radius, fill=255)
    im.putalpha(m)
    return im


def cover(arr, w, h, cx=0.5, cy=0.5):
    """Crop an RGB array to aspect w:h around (cx, cy) and resize."""
    ih, iw = arr.shape[:2]; ar = w / h
    if iw / ih > ar: nw, nh = int(ih * ar), ih
    else: nw, nh = iw, int(iw / ar)
    x0 = int(clamp(cx * iw - nw / 2, 0, iw - nw)); y0 = int(clamp(cy * ih - nh / 2, 0, ih - nh))
    return cv2.resize(arr[y0:y0 + nh, x0:x0 + nw], (w, h), interpolation=cv2.INTER_AREA)


_IMG = {}
def img(name):
    if name not in _IMG:
        p = os.path.join(HERE, "shots", name)
        _IMG[name] = np.asarray(Image.open(p).convert("RGB"))
    return _IMG[name]


_LOGO = {}
def logo(width):
    if width not in _LOGO:
        png = cairosvg.svg2png(url=os.path.join(HERE, "maghakian-logo-horizontal-light.svg"), output_width=width)
        _LOGO[width] = Image.open(io.BytesIO(png)).convert("RGBA")
    return _LOGO[width]


def triangle_img(size, color, alpha=255):
    im = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    ImageDraw.Draw(im).polygon([(size / 2, size * 0.08), (size * 0.95, size * 0.88), (size * 0.05, size * 0.88)], fill=color + (alpha,))
    return im


def path(cv, t, idx, dark=True):
    """10-station path across the top: done = white, current = red, next = outline."""
    d = ImageDraw.Draw(cv)
    x0, x1, y = 110, W - 110, 120
    col = (255, 255, 255, 90) if dark else (17, 17, 17, 70)
    d.line([x0, y, x1, y], fill=col, width=3)
    gap = (x1 - x0) / (STEPS - 1)
    k = e_out_cubic(t / 0.5)
    d.line([x0, y, x0 + gap * (idx - 2 + k), y], fill=RED, width=5)
    for i in range(STEPS):
        x = x0 + gap * i
        if i < idx - 1: d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=WHITE if dark else GRAPH)
        elif i == idx - 1:
            r = 9 + 7 * e_out_back(t / 0.3)
            d.ellipse([x - r, y - r, x + r, y + r], fill=RED)
        else: d.ellipse([x - 8, y - 8, x + 8, y + 8], outline=col, width=3)


def header(cv, t, n, title, dark=True, size=170):
    num = T(f"{n:02d}", "BB", 230, RED)
    anim(cv, t, 0.0, num, 80, 230, "left", "lt", sfx=None)
    tt = fit(title, "BB", size, W - 160 - num.width - 30, fill=WHITE if dark else GRAPH)
    anim(cv, t, 0.5 * B, tt, 80 + num.width + 30, 230 + num.height - 8, "left", "lb", sfx="hit")
    put(cv, T(f"ՔԱՅԼ {n} / 10", "MSB", 28, GREY, track=3), 84, 200, "lb", alpha=clamp(t / 0.2))


def desc(cv, t, t0, text, y=1690, size=44, color=WHITE, dark_box=True):
    im = T(text, "MB", size, color)
    if im.width > W - 140: im = fit(text, "MB", size, W - 140, fill=color)
    anim(cv, t, t0, im, W / 2, y, "up")


def page_img(seed, w=330, h=430):
    im = Image.new("RGBA", (w, h), (250, 248, 244, 255)); d = ImageDraw.Draw(im)
    rng = np.random.default_rng(seed); y = 40
    d.rectangle([30, y, 30 + 140, y + 14], fill=RED); y += 46
    while y < h - 40:
        d.rectangle([30, y, 30 + int(rng.uniform(150, w - 60)), y + 10], fill=(170, 170, 170)); y += 26
    return im

_LOGOS = None
def partner_logos():
    global _LOGOS
    if _LOGOS is None:
        _LOGOS = []
        for f in ["shant-tv.svg", "1tv.svg", "kinodaran.svg", "armflix.webp", "nor-hayastan.webp"]:
            p = os.path.join(HERE, "logos", f)
            if f.endswith(".svg"): im = Image.open(io.BytesIO(cairosvg.svg2png(url=p, output_height=200))).convert("RGBA")
            else: im = Image.open(p).convert("RGBA")
            a = np.asarray(im).astype(np.float32)
            lum = (a[..., 0] * .3 + a[..., 1] * .59 + a[..., 2] * .11)
            alpha = a[..., 3]
            if alpha.min() > 250:  # opaque raster: key out the background by luminance distance
                bgc = np.median(np.concatenate([a[0, :, :3], a[-1, :, :3]]), axis=0)
                dist = np.abs(a[..., :3] - bgc).sum(-1)
                alpha = np.clip(dist * 2, 0, 255)
            out = np.zeros_like(a); out[..., :3] = 255; out[..., 3] = alpha
            im = Image.fromarray(out.astype(np.uint8), "RGBA")
            bb = im.getbbox(); im = im.crop(bb) if bb else im
            s = min(170 / im.width, 90 / im.height); im = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.LANCZOS)
            _LOGOS.append(im)
    return _LOGOS

def digits(n, t, t0, dur):
    return int(round(n * e_out_cubic(clamp((t - t0) / dur))))


def band(cv, name, t, y, dur, z0=1.0, z1=1.07, anchor="mm", alpha=1.0, dk=0.0, frame=False):
    """Cinemascope footage band (1080x452), slow push-in."""
    a = clip(name).at(t)
    a = zoom(a, z0 + (z1 - z0) * e_inout(t / dur))
    if dk: a = darken(a, dk)
    im = Image.fromarray(a).convert("RGBA")
    put(cv, im, W / 2, y, anchor, 1, alpha)


def label(cv, t, t0, text, x, y, anchor="lb"):
    im = T(text, "MSB", 30, (215, 215, 215), track=1)
    anim(cv, t, t0, im, x, y, "left", anchor)


def scaled(fn, old, new):
    """Run a scene written in `old` beat units inside `new` real beats."""
    def g(t):
        global B
        B = new * BEAT / old
        try:
            return fn(t)
        finally:
            B = BEAT
    return g


# ---------- 1. hook ----------
def s_hook(t):
    cv = bg(BLACK)
    band(cv, "bl_red", t, 470, 8 * B, 1.0, 1.12)
    d = ImageDraw.Draw(cv); d.rectangle([0, 244, W, 247], fill=RED)
    label(cv, t, 0.5 * B, "«Բլոկադա» · դահլիճը", 60, 740, "lt")
    anim(cv, t, 0.0, T("Գաղափարը", "MXB", 76), W / 2, 900, "pop")
    anim(cv, t, 1 * B, fit("ՄԵԿ ՆԱԽԱԴԱՍՈՒԹՅՈՒՆ Է", "BB", 170, 980), W / 2, 1060, "stamp", sfx="impact")
    anim(cv, t, 3 * B, T("իսկ սերիալը՝", "MXB", 66), W / 2, 1250, "pop")
    anim(cv, t, 4 * B, T("198 ՍԵՐԻԱ", "BB", 300, RED), W / 2, 1450, "stamp", sfx="boom")
    anim(cv, t, 5 * B, T("«Երկուսով», Շանթ TV", "MSB", 34, (210, 210, 210)), W / 2, 1610, "up")
    anim(cv, t, 6 * B, T("Ինչպե՞ս է մեկը դառնում մյուսը։", "MB", 50), W / 2, 1740, "up")
    return grain(cv, t, 7)


# ---------- 2. title ----------
def s_title(t):
    cv = bg(RED)
    tri = triangle_img(1300, (0, 0, 0), 60)
    put(cv, tri, W / 2, 1010, "mm", 0.86 + 0.12 * e_out_cubic(t / (6 * B)), clamp(t / 0.25), rot=35)
    put(cv, T("ԿԻՆՈՅԻ ԽՈՀԱՆՈՑ · 02", "MSB", 30, track=4), 90, 150, "lt", alpha=clamp(t / .2))
    put(cv, T("MAGHAKIAN SCRIPTS", "MSB", 30, track=4), W - 90, 150, "rt", alpha=clamp(t / .2))
    anim(cv, t, 0.0, fit("ԳԱՂԱՓԱՐԻՑ", "BB", 330, 980), W / 2, 760, "stamp", sfx="impact")
    anim(cv, t, 1.5 * B, T("ՄԻՆՉԵՎ", "BB", 250), W / 2, 1000, "stamp", sfx="hit")
    anim(cv, t, 3 * B, T("ԵԹԵՐ", "BB", 420), W / 2, 1290, "stamp", sfx="impact")
    anim(cv, t, 4 * B, T("10 քայլ, որ անցնում է ամեն սերիալ", "MSB", 42), W / 2, 1560, "up")
    return grain(cv, t, 6)


# ---------- 3. idea ----------
def s_idea(t):
    cv = bg(BLACK); path(cv, t, 1); header(cv, t, 1, "ԳԱՂԱՓԱՐ")
    fr = zoom(cover(img("ani_paper.jpg"), 1000, 522, 0.5, 0.42), 1.0 + 0.08 * e_inout(t / (6 * B)), 0.5, 0.5)
    put(cv, card_from(fr, 1000, 522), W / 2, 880, "mm", 0.94 + 0.06 * e_out_cubic(t / 0.3), clamp(t / 0.12))
    anim(cv, t, 1.5 * B, T("Ամեն ինչ սկսվում է մեկ հարցից.", "MB", 44, (200, 200, 200)), W / 2, 1290, "up")
    anim(cv, t, 2.5 * B, T("«Իսկ ի՞նչ կլինի, եթե...»", "MXB", 72), W / 2, 1420, "stamp", sfx="hit")
    return grain(cv, t, 6)


# ---------- 4. logline ----------
LOGLINE = ["Մեկ հարսնացու, երկու տղամարդ", "ու մի ամուսնություն, որ սկսվեց", "ոչ թե սիրուց, այլ ընտանիքների", "վախից։"]
def s_logline(t):
    art = img("ani_hands.jpg")
    cv = to_cv(darken(cv2.GaussianBlur(cover(art, W, H, 0.5, 0.5), (0, 0), 28), 0.6))
    path(cv, t, 2); header(cv, t, 2, "ԼՈԳԼԱՅՆ")
    k = 1.0 + 0.07 * e_inout(t / (8 * B))
    put(cv, card_from(zoom(cover(art, 760, 600, 0.5, 0.55), k), 760, 600), W / 2, 820, "mm", 0.94 + 0.06 * e_out_cubic(t / 0.3), clamp(t / 0.12), rot=-2)
    cw, chh = 940, 330
    card = Image.new("RGBA", (cw, chh), (255, 255, 255, 245))
    ImageDraw.Draw(card).rectangle([0, 0, 10, chh], fill=RED)
    total = sum(len(s) for s in LOGLINE); t0, t1 = 1.0 * B, 5.0 * B
    for i in range(0, total, 2): REG.add(t0 + (t1 - t0) * i / total, "type")
    k = total if t >= t1 else max(0, int(total * (t - t0) / (t1 - t0)))
    y = 30
    for line in LOGLINE:
        part = line[:max(0, min(len(line), k))]; k -= len(line)
        if part: card.alpha_composite(T(part, "MB", 46, GRAPH), (40, y))
        y += 70
    if t >= 0.8 * B:
        put(cv, card, W / 2, 1310, "mm", 0.96 + 0.04 * e_out_cubic((t - 0.8 * B) / 0.25), clamp((t - 0.8 * B) / 0.1))
    anim(cv, t, 5.5 * B, T("«Երկուսով» · 198 սերիա · Շանթ TV", "MSB", 32, (210, 210, 210)), W / 2, 1510, "up")
    anim(cv, t, 6 * B, fit("հերոս + նպատակ + խոչընդոտ = 1 նախադասություն", "MB", 40, W - 140), W / 2, 1700, "up")
    return grain(cv, t, 6)


# ---------- 5. synopsis ----------
def s_synopsis(t):
    cv = bg(BLACK); path(cv, t, 3); header(cv, t, 3, "ՍԻՆՈՓՍԻՍ")
    fr = zoom(cover(img("ani_think.jpg"), 1000, 522, 0.5, 0.32), 1.0 + 0.08 * e_inout(t / (6 * B)), 0.55, 0.45)
    put(cv, card_from(fr, 1000, 522), W / 2, 760, "mm", 0.94 + 0.06 * e_out_cubic(t / 0.3), clamp(t / 0.12))
    for i in range(3):
        t0 = (1.5 + 0.5 * i) * B
        if i == 0: REG.add(qb(t0), "paper")
        if t >= qb(t0):
            k = e_out_back((t - qb(t0)) / 0.3, 1.4)
            put(cv, page_img(i), 280 + i * 260, 1260 + (1 - k) * 300, "mm", 1, clamp((t - qb(t0)) / 0.1), rot=(-8, 2, 9)[i])
    desc(cv, t, 4 * B, "1–2 էջ՝ ամբողջ պատմությունը սկզբից մինչև վերջ", y=1680, size=40)
    return grain(cv, t, 6)


# ---------- 6. bible ----------
def s_bible(t):
    cv = bg(BLACK); path(cv, t, 4); header(cv, t, 4, "ԲԱՅԲԼ")
    art = zoom(cover(img("ani_window.jpg"), 820, 1000, 0.5, 0.45), 1.0 + 0.06 * e_inout(t / (6 * B)))
    put(cv, card_from(art, 820, 1000), W / 2, 1000, "mm", 0.94 + 0.06 * e_out_cubic(t / 0.3), clamp(t / 0.12))
    chips = [("աշխարհը", 230, 700, -6), ("հերոսները", 860, 820, 5), ("կոնֆլիկտը", 210, 1180, 4), ("սեզոնի ուղին", 850, 1330, -4)]
    for i, (txt, x, y, r) in enumerate(chips):
        s = T(txt, "MXB", 44, WHITE); pill = Image.new("RGBA", (s.width + 56, s.height + 34), RED + (255,)); pill.alpha_composite(s, (28, 17))
        anim(cv, t, (1.5 + 0.5 * i) * B, pill, x, y, "pop", rot=r)
    desc(cv, t, 4 * B, "սերիալի «անձնագիրը», որ կարդում է պրոդյուսերը", y=1640, size=40)
    return grain(cv, t, 6)


# ---------- 7. episode plan ----------
def s_plan(t):
    cv = bg(BLACK); path(cv, t, 5); header(cv, t, 5, "ՍԵՐԻԱՆԵՐԻ ՊԼԱՆ")
    d = ImageDraw.Draw(cv)
    cols, n = 18, 198; rows = math.ceil(n / cols)
    gx0, gy0, cell, gap = 90, 560, 46, 4
    t0, t1 = 0.5 * B, 4.5 * B
    k = int(n * e_inout(clamp((t - t0) / (t1 - t0))))
    REG.add(qb(t0), "swoosh")
    for i in range(n):
        r, c = divmod(i, cols)
        x, y = gx0 + c * (cell + gap), gy0 + r * (cell + gap)
        if i < k - 1: d.rounded_rectangle([x, y, x + cell, y + cell], radius=6, fill=(235, 235, 235))
        elif i == k - 1: d.rounded_rectangle([x, y, x + cell, y + cell], radius=6, fill=RED)
        else: d.rounded_rectangle([x, y, x + cell, y + cell], radius=6, outline=(70, 70, 70), width=2)
    num = T(f"{max(1, k):03d}", "BB", 260, WHITE)
    box = Image.new("RGBA", (num.width + 60, num.height + 40), (0, 0, 0, 225)); box.alpha_composite(num, (30, 20))
    if t >= t0: put(cv, box, W / 2, 1110, "mm")
    anim(cv, t, 4.5 * B, T("ՍԵՐԻԱ", "BB", 90, RED), W / 2, 1290, "stamp", sfx="hit")
    desc(cv, t, 5 * B, "ամեն սերիայի կմախքը՝ առաջին բառից առաջ", y=1700, size=40)
    return grain(cv, t, 5)


# ---------- 8. script ----------
_PAGE = None
def script_page():
    global _PAGE
    if _PAGE is None:
        w, h = 1000, 600
        im = Image.new("RGBA", (w, h), (246, 244, 238, 255)); d = ImageDraw.Draw(im)
        im.alpha_composite(T("ԻՆՏ. ՀԻՎԱՆԴԱՆՈՑԻ ՄԻՋԱՆՑՔ — ՕՐ", "MB", 32, GRAPH), (60, 50))
        rng = np.random.default_rng(3); y = 118
        for _ in range(3):
            d.rectangle([60, y, 60 + int(rng.uniform(600, 880)), y + 12], fill=(150, 150, 150)); y += 30
        y += 26
        nm = T("ԲԺԻՇԿ", "MB", 30, GRAPH); im.alpha_composite(nm, ((w - nm.width) // 2, y)); y += 56
        for ww in (520, 460, 300):
            d.rectangle([(w - ww) // 2, y, (w + ww) // 2, y + 12], fill=(150, 150, 150)); y += 30
        y += 26
        for _ in range(3):
            d.rectangle([60, y, 60 + int(rng.uniform(500, 880)), y + 12], fill=(150, 150, 150)); y += 30
        d.rectangle([0, 0, 8, h], fill=RED)
        _PAGE = im
    return _PAGE

def s_script(t):
    cv = bg(BLACK); path(cv, t, 6); header(cv, t, 6, "ՍՑԵՆԱՐ")
    band(cv, "bk_soldiers", t, 450, 8 * B, 1.0, 1.06, anchor="mt")
    label(cv, t, 0.5 * B, "«Բեկորներ» · Շանթ TV", 60, 945, "lt")
    if t >= 1 * B:
        k = e_out_expo((t - 1 * B) / 0.35)
        put(cv, script_page(), W / 2, 1010 + (1 - k) * 420, "mt", 1, clamp((t - 1 * B) / 0.1), rot=-1.5)
    REG.add(qb(1 * B), "paper")
    st = T("մենք այստեղ ենք", "MB", 34, WHITE)
    pill = Image.new("RGBA", (st.width + 50, st.height + 34), RED + (255,)); pill.alpha_composite(st, (25, 17))
    anim(cv, t, 2 * B, pill, 860, 1040, "pop", rot=-5)
    d = ImageDraw.Draw(cv); d.rectangle([0, 1640, W, H], fill=(0, 0, 0))
    desc(cv, t, 3 * B, "գրվում է → կարդացվում է → վերագրվում է", y=1720, size=42)
    return grain(cv, t, 5)


# ---------- 9. pre-production ----------
def s_prep(t):
    cv = bg(BLACK); path(cv, t, 7); header(cv, t, 7, "ՆԱԽԱՊԱՏՐԱՍՏՈՒՄ")
    d = ImageDraw.Draw(cv)
    days = ["ԵՐԿ", "ԵՐՔ", "ՉՐՔ", "ՀՆԳ", "ՈՒՐԲ", "ՇԲԹ"]
    gx0, gy0, cw, ch, gp = 90, 600, 140, 104, 8
    for c, dn in enumerate(days):
        put(cv, T(dn, "MSB", 28, GREY), gx0 + c * (cw + gp) + cw / 2, gy0 - 34, "mm", alpha=clamp(t / 0.2))
    rng = np.random.default_rng(5)
    plan = rng.choice([0, 1, 1, 1, 2], size=30)
    t0, t1 = 0.5 * B, 3.5 * B
    k = int(30 * clamp((t - t0) / (t1 - t0)))
    for i in range(30):
        r, c = divmod(i, 6)
        x, y = gx0 + c * (cw + gp), gy0 + r * (ch + gp)
        d.rounded_rectangle([x, y, x + cw, y + ch], radius=10, outline=(70, 70, 70), width=2)
        if i < k:
            col = {0: (45, 45, 45), 1: RED, 2: (235, 235, 235)}[int(plan[i])]
            d.rounded_rectangle([x + 6, y + 6, x + cw - 6, y + ch - 6], radius=8, fill=col)
            put(cv, T(str(i + 1), "MSB", 24, WHITE if plan[i] != 2 else GRAPH), x + 16, y + 12, "lt")
    chips = ["քասթինգ", "լոկացիաներ", "նախահաշիվ", "նկարահանման պլան"]
    x = 90; y = 1240
    for i, cname in enumerate(chips):
        s = T(cname, "MB", 36, WHITE); pill = Image.new("RGBA", (s.width + 44, s.height + 28), (0, 0, 0, 0))
        ImageDraw.Draw(pill).rounded_rectangle([0, 0, pill.width - 1, pill.height - 1], radius=pill.height // 2, outline=WHITE + (255,), width=3)
        pill.alpha_composite(s, (22, 14))
        if x + pill.width > W - 90: x = 90; y += pill.height + 18
        anim(cv, t, (2 + 0.5 * i) * B, pill, x, y, "pop", "lt")
        x += pill.width + 18
    desc(cv, t, 4.5 * B, "սա գծային պրոդյուսերի աշխատանքն է", y=1640, size=42, color=RED)
    return grain(cv, t, 5)


# ---------- 10. shooting ----------
def viewfinder(cv, t, x0, y0, x1, y1):
    d = ImageDraw.Draw(cv); L = 60; c = (255, 255, 255)
    for (x, y, sx, sy) in [(x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)]:
        d.line([x, y, x + sx * L, y], fill=c, width=4); d.line([x, y, x, y + sy * L], fill=c, width=4)
    if int(t * 2) % 2 == 0: d.ellipse([x0 + 30, y0 + 30, x0 + 56, y0 + 56], fill=RED)
    put(cv, T("REC", "MSB", 28), x0 + 70, y0 + 43, "lm")
    fr = int(t * 25); tc = f"00:12:{4 + fr // 25 // 60:02d}:{fr % 25:02d}"
    put(cv, T(tc, "MSB", 28), x1 - 30, y0 + 43, "rm")
    put(cv, T("4K · 25P · ISO 800", "MSB", 24, (220, 220, 220)), x1 - 30, y1 - 36, "rm")
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    d.line([cx - 22, cy, cx + 22, cy], fill=(255, 255, 255), width=2); d.line([cx, cy - 22, cx, cy + 22], fill=(255, 255, 255), width=2)

def s_shoot(t):
    a = clip("bk_door").at(t)
    back = cv2.GaussianBlur(cover(a, W, H), (0, 0), 30)
    cv = to_cv(darken(back, 0.6)); path(cv, t, 8); header(cv, t, 8, "ՆԿԱՐԱՀԱՆՈՒՄ")
    band(cv, "bk_door", t, 900, 6 * B, 1.0, 1.08)
    viewfinder(cv, t, 40, 674, W - 40, 1126)
    label(cv, t, 1.5 * B, "«Բեկորներ» · Շանթ TV", 60, 1170, "lt")
    desc(cv, t, 2.5 * B, "սցենարի ամեն տող դառնում է կադր", y=1450, size=46)
    return grain(cv, t, 6)


# ---------- 11. edit ----------
def s_edit(t):
    cv = bg(BLACK); path(cv, t, 9); header(cv, t, 9, "ՄՈՆՏԱԺ")
    strip = Image.new("RGBA", (W + 1400, 420), (20, 20, 20, 255)); sd = ImageDraw.Draw(strip)
    for x in range(10, strip.width, 60):
        sd.rounded_rectangle([x, 18, x + 32, 46], radius=5, fill=(0, 0, 0)); sd.rounded_rectangle([x, 374, x + 32, 402], radius=5, fill=(0, 0, 0))
    for i in range(8):
        im = Image.fromarray(cover(img(f"strip_{i}.jpg"), 300, 300, 0.5, 0.45)).convert("RGBA")
        strip.alpha_composite(im, (20 + i * 320, 60))
    off = int(1400 * e_inout(t / (6 * B)))
    put(cv, strip.crop((off, 0, off + W, 420)), 0, 620, "lt", alpha=clamp(t / 0.12))
    d = ImageDraw.Draw(cv)
    for b in range(1, 4):
        if b * BEAT <= t < b * BEAT + 0.1:
            d.rectangle([W // 2 - 4, 590, W // 2 + 4, 1070], fill=RED)
    d.polygon([(W // 2 - 20, 580), (W // 2 + 20, 580), (W // 2, 606)], fill=RED)
    tracks = ["ՊԱՏԿԵՐ", "ՁԱՅՆ", "ԳՈՒՅՆ", "ԵՐԱԺՇՏՈՒԹՅՈՒՆ"]
    for i, nm in enumerate(tracks):
        y = 1150 + i * 90; tt = (0.5 + 0.5 * i) * B
        if t >= qb(tt):
            k = e_out_cubic((t - qb(tt)) / 0.4)
            put(cv, T(nm, "BB", 50), 90, y + 30, "lm", 1, k)
            rng = np.random.default_rng(i + 11); x = 430
            while x < 430 + (W - 520) * k:
                w = rng.uniform(70, 200)
                d.rounded_rectangle([x, y + 4, min(x + w - 8, 430 + (W - 520) * k), y + 56], radius=8,
                                    fill=(120, 18, 32) if i == 0 else (60, 60, 60), outline=(110, 110, 110))
                x += w
    desc(cv, t, 3.5 * B, "կտրել, հավաքել, ռիթմ տալ", y=1610, size=44)
    return grain(cv, t, 5)


# ---------- 12. on air ----------
def s_air(t):
    cv = bg(BLACK); path(cv, t, 10); header(cv, t, 10, "ԵԹԵՐ")
    sw = 4 * B
    fr = clip("mgo_phone").at(t) if t < sw else clip("mgo_poster").at(t - sw)
    if t >= sw: REG.add(sw, "swoosh")
    ph = Image.new("RGBA", (560, 960), (0, 0, 0, 0)); pd = ImageDraw.Draw(ph)
    pd.rounded_rectangle([0, 0, 559, 959], radius=56, fill=(30, 30, 30, 255))
    scr = card_from(fr, 520, 920, radius=40); ph.alpha_composite(scr, (20, 20))
    put(cv, ph, W / 2, 970, "mm", 0.9 + 0.1 * e_out_back(t / 0.3), clamp(t / 0.12))
    live = T("ԵԹԵՐՈՒՄ", "MB", 30, WHITE); lp = Image.new("RGBA", (live.width + 76, live.height + 24), RED + (255,)); lp.alpha_composite(live, (56, 12))
    ImageDraw.Draw(lp).ellipse([20, lp.height // 2 - 9, 38, lp.height // 2 + 9], fill=WHITE + (255,))
    if int(t * 2.2) % 2 == 0 or t < 1: put(cv, lp, W / 2, 560, "mm", alpha=clamp(t / 0.15))
    label(cv, t, 1 * B, "«Մի գեղեցիկ օր» · Շանթ TV", W / 2 - 260, 1470, "lt")
    lg = partner_logos()
    xs = np.linspace(150, W - 150, len(lg))
    for i, (x, im) in enumerate(zip(xs, lg)):
        anim(cv, t, (2.5 + 0.5 * i) * B, im, x, 1600, "pop")
    anim(cv, t, 5.5 * B, T("հարթակներ, որտեղ եթեր են դուրս եկել մեր սերիալները", "MM", 32, (200, 200, 200)), W / 2, 1730, "up")
    return grain(cv, t, 5)


# ---------- 13. proof (real beats) ----------
def s_proof(t):
    D = 8 * BEAT
    cv = bg(BLACK)
    REG.add(0.0, "braam")
    band(cv, "bl_ovation", t, 500, D, 1.0, 1.10)
    label(cv, t, 0.5 * BEAT, "«Բլոկադա» · դահլիճը ոտքի վրա", 60, 750, "lt")
    if t >= 1 * BEAT:
        n1 = digits(48, t, 1 * BEAT, 1.2 * BEAT)
        put(cv, T(f"{n1}", "BB", 250), W / 2, 980, "mm", 0.9 + 0.1 * e_out_back((t - 1 * BEAT) / 0.25))
        put(cv, T("ՆԱԽԱԳԻԾ", "BB", 90, RED), W / 2, 1130, "mm", alpha=clamp((t - 1.3 * BEAT) / 0.1))
    REG.add(1 * BEAT, "impact")
    if t >= 3 * BEAT:
        n2 = digits(2300, t, 3 * BEAT, 1.5 * BEAT)
        put(cv, T(f"{n2}+", "BB", 250), W / 2, 1340, "mm", 0.9 + 0.1 * e_out_back((t - 3 * BEAT) / 0.25))
        put(cv, T("ՍԵՐԻԱ", "BB", 90, RED), W / 2, 1490, "mm", alpha=clamp((t - 3.3 * BEAT) / 0.1))
    REG.add(3 * BEAT, "impact")
    anim(cv, t, 5 * BEAT, fit("2016-ից՝ հեռուստատեսության, կինոյի ու բեմի համար", "MSB", 38, W - 140), W / 2, 1660, "up")
    return grain(cv, t, 6)


# ---------- 14. end: keyword CTA (real beats) ----------
def comment_bubble(word):
    s = T(word, "BB", 200, WHITE)
    w, h = s.width + 120, s.height + 70
    im = Image.new("RGBA", (w, h + 50), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=48, fill=RED + (255,))
    d.polygon([(80, h - 2), (150, h - 2), (70, h + 48)], fill=RED + (255,))
    im.alpha_composite(s, (60, 35))
    return im

def s_end(t):
    LOGO_AT = 11 * BEAT
    cv = bg(BLACK)
    if t < LOGO_AT:
        anim(cv, t, 0.0, T("Չգիտե՞ս՝ որտեղից", "MXB", 74), W / 2, 470, "up")
        anim(cv, t, 0.5 * BEAT, T("սկսել սցենարը։", "MXB", 74), W / 2, 570, "up")
        anim(cv, t, 2 * BEAT, T("ԳՐԻՐ", "BB", 190), W / 2, 790, "stamp", sfx="impact")
        anim(cv, t, 3 * BEAT, comment_bubble("ՍՑԵՆԱՐ"), W / 2, 1060, "stamp", sfx="boom")
        anim(cv, t, 4.5 * BEAT, T("մեկնաբանություններում,", "MB", 48), W / 2, 1310, "up")
        anim(cv, t, 5 * BEAT, fit("ու քայլերի հերթականությունը", "MB", 48, W - 140), W / 2, 1385, "up")
        anim(cv, t, 5.5 * BEAT, T("կուղարկենք Direct-ով", "MB", 48, RED), W / 2, 1460, "up")
        put(cv, logo(300), W / 2, 1720, "mm", 1, clamp((t - 6 * BEAT) / 0.4) * 0.8)
    else:
        u = t - LOGO_AT
        put(cv, logo(700), W / 2, 900, "mm", 0.92 + 0.08 * e_out_cubic(u / 0.6), clamp(u / 0.25))
        d = ImageDraw.Draw(cv); k = e_out_cubic(u / 0.5); d.line([W / 2 - 80 * k, 690, W / 2 + 80 * k, 690], fill=RED, width=6)
        put(cv, T("maghakianscripts.com", "MSB", 36, GREY), W / 2, 1140, "mm", 1, clamp((u - 0.4) / 0.3))
    REG.add(LOGO_AT, "end")
    return grain(cv, t, 4)


SCENES = [
    ("01_hook", 6 * BEAT, scaled(s_hook, 8, 6)), ("02_title", 4 * BEAT, scaled(s_title, 6, 4)),
    ("03_idea", 4 * BEAT, scaled(s_idea, 6, 4)), ("04_logline", 6 * BEAT, scaled(s_logline, 8, 6)),
    ("05_synopsis", 4 * BEAT, scaled(s_synopsis, 6, 4)), ("06_bible", 4 * BEAT, scaled(s_bible, 6, 4)),
    ("07_plan", 4 * BEAT, scaled(s_plan, 6, 4)), ("08_script", 4 * BEAT, scaled(s_script, 6, 4)),
    ("09_prep", 4 * BEAT, scaled(s_prep, 6, 4)), ("10_shoot", 4 * BEAT, scaled(s_shoot, 6, 4)),
    ("11_edit", 4 * BEAT, scaled(s_edit, 6, 4)), ("12_air", 6 * BEAT, scaled(s_air, 8, 6)),
    ("13_proof", 8 * BEAT, s_proof), ("14_end", 14 * BEAT, s_end),
]
TRANSITIONS = [
    ("flash", 6, {}), ("zoom", 10, {}), ("whip", 8, {"dir": "left"}), ("paper", 10, {}),
    ("glitch", 6, {}), ("stripes", 10, {}), ("iris", 12, {"c": (540, 1010)}), ("whip", 8, {"dir": "up"}),
    ("leak", 10, {}), ("wipe", 10, {}), ("zoom", 10, {}), ("whip", 8, {"dir": "down"}), ("flash", 6, {}),
]
