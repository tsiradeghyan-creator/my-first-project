"""«Բեկորներ»՝ ապրիլից մինչև եթեր — seamless 10-slide panorama carousel (1080x1350 each).
Real frames from the Bekorner teaser / anons / wrap-day stories inside glass shards that cross slide edges."""
import io, math, os, glob, random
import numpy as np, cv2, cairosvg
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
ENGINES = os.path.dirname(HERE)
FONTS = os.path.join(ENGINES, "fonts")
SW, SH, N = 1080, 1350, 10
W, H = SW * N, SH
BLACK, WHITE, GRAPH, RED, GREY = (0, 0, 0), (255, 255, 255), (17, 17, 17), (217, 4, 41), (150, 150, 150)
F = {"BB": "Bebas-Arm.ttf", "MXB": "Montserratarm-ExtraBold.otf", "MB": "Montserratarm-Bold.otf",
     "MSB": "Montserratarm-SemiBold.otf", "MM": "Montserratarm-Medium.otf"}
ALL_TEXT = []

def font(k, s): return ImageFont.truetype(os.path.join(FONTS, F[k]), s)

def text(cv, xy, s, k, size, fill=WHITE, anchor="la", track=0):
    ALL_TEXT.append((s, k))
    d = ImageDraw.Draw(cv); f = font(k, size)
    if not track:
        d.text(xy, s, font=f, fill=fill, anchor=anchor); return d.textbbox(xy, s, font=f, anchor=anchor)
    x, y = xy
    for ch in s:
        d.text((x, y), ch, font=f, fill=fill, anchor="ls" if anchor.endswith("s") else "la"); x += d.textlength(ch, font=f) + track
    return (xy[0], xy[1], x, xy[1] + size)

def para(cv, x, y, lines, k, size, fill=WHITE, lh=1.28):
    for i, ln in enumerate(lines):
        text(cv, (x, y + i * size * lh), ln, k, size, fill)
    return y + len(lines) * size * lh

def load(name):
    p = os.path.join(HERE, "frames", name)
    im = cv2.imread(p)[..., ::-1]
    return im

def crop_wm(a):
    """remove the shanttv.com / SHANT watermarks (top strip) of teaser frames"""
    h, w = a.shape[:2]
    return a[int(h * 0.075):, :]

def cover(a, w, h, cx=0.5, cy=0.5):
    ih, iw = a.shape[:2]; ar = w / h
    if iw / ih > ar: nw, nh = int(ih * ar), ih
    else: nw, nh = iw, int(iw / ar)
    x0 = int(min(max(cx * iw - nw / 2, 0), iw - nw)); y0 = int(min(max(cy * ih - nh / 2, 0), ih - nh))
    return cv2.resize(np.ascontiguousarray(a[y0:y0 + nh, x0:x0 + nw]), (w, h), interpolation=cv2.INTER_LANCZOS4 if nw < w else cv2.INTER_AREA)

def grade(a, sat=0.9, con=1.08):
    f = a.astype(np.float32)
    g = f.mean(-1, keepdims=True)
    f = g + (f - g) * sat
    f = (f - 128) * con + 124
    return np.clip(f, 0, 255).astype(np.uint8)

def bw(a):
    g = cv2.cvtColor(a, cv2.COLOR_RGB2GRAY)
    g = np.clip((g.astype(np.float32) - 128) * 1.2 + 128, 0, 255).astype(np.uint8)
    return np.stack([g] * 3, -1)


# ---------------- shards ----------------
def shard_cells(R, rays, rings, seed, jag=0.18):
    rng = random.Random(seed)
    a0 = rng.uniform(0, math.tau)
    angs = sorted((a0 + (i + rng.uniform(-0.3, 0.3)) * math.tau / rays) for i in range(rays))
    radii = [[R * (r + (rng.uniform(-jag, jag) * (r - rings[k - 1]) if 0 < k < len(rings) - 1 else 0))
              for k, r in enumerate(rings)] for _ in range(rays)]
    cells = []
    for i in range(rays):
        j = (i + 1) % rays
        a1, a2 = angs[i], angs[j] + (math.tau if j == 0 else 0)
        for k in range(len(rings) - 1):
            r1i, r2i = radii[i][k], radii[i][k + 1]
            r1j, r2j = radii[j][k], radii[j][k + 1]
            pts = [(r1i * math.cos(a1), r1i * math.sin(a1)), (r2i * math.cos(a1), r2i * math.sin(a1)),
                   (r2j * math.cos(a2), r2j * math.sin(a2)), (r1j * math.cos(a2), r1j * math.sin(a2))]
            if k == 0 and rings[0] == 0: pts = [(0, 0), pts[1], pts[2]]
            cells.append(dict(pts=pts, ring=k, ray=i, mid=((a1 + a2) / 2)))
    return cells

def draw_shard(cv, img_full, pts, origin, offset, rot, edge=True, shadow=True, gloss=True, refr=(0, 0), shade=0.0, edge_a=200):
    """img_full: RGB array already aligned to the cluster box; origin = top-left of that box on canvas."""
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    x0, y0, x1, y1 = int(min(xs)) - 2, int(min(ys)) - 2, int(max(xs)) + 3, int(max(ys)) + 3
    h, w = img_full.shape[:2]
    cx0, cy0 = max(0, x0), max(0, y0); cx1, cy1 = min(w, x1), min(h, y1)
    if cx1 <= cx0 or cy1 <= cy0: return
    rx, ry = refr
    sx0, sy0 = int(min(max(cx0 + rx, 0), w - (cx1 - cx0))), int(min(max(cy0 + ry, 0), h - (cy1 - cy0)))
    src = img_full[sy0:sy0 + (cy1 - cy0), sx0:sx0 + (cx1 - cx0)]
    if shade: src = (src.astype(np.float32) * (1 - shade)).astype(np.uint8)
    piece = Image.fromarray(np.ascontiguousarray(src)).convert("RGBA")
    m = Image.new("L", piece.size, 0)
    ImageDraw.Draw(m).polygon([(px - cx0, py - cy0) for px, py in pts], fill=255)
    piece.putalpha(m)
    if gloss:
        g = Image.new("L", piece.size, 0); gd = ImageDraw.Draw(g)
        for yy in range(piece.size[1]):
            gd.line([(0, yy), (piece.size[0], yy)], fill=int(36 * max(0, 1 - yy / max(1, piece.size[1]) * 1.6)))
        white = Image.new("RGBA", piece.size, (255, 255, 255, 0)); white.putalpha(Image.fromarray(np.minimum(np.asarray(g), np.asarray(m))))
        piece = Image.alpha_composite(piece, white)
    if edge:
        e = Image.new("RGBA", piece.size, (0, 0, 0, 0))
        ImageDraw.Draw(e).polygon([(px - cx0, py - cy0) for px, py in pts], outline=(255, 255, 255, edge_a), width=2)
        piece = Image.alpha_composite(piece, e)
    pw, ph = piece.size
    piece = piece.rotate(rot, resample=Image.BICUBIC, expand=True)
    dx, dy = (piece.size[0] - pw) / 2, (piece.size[1] - ph) / 2
    X = int(origin[0] + cx0 + offset[0] - dx); Y = int(origin[1] + cy0 + offset[1] - dy)
    if shadow:
        sh = Image.new("RGBA", piece.size, (0, 0, 0, 0)); sh.putalpha(piece.split()[3].point(lambda v: int(v * 0.7)))
        sh = sh.filter(ImageFilter.GaussianBlur(shadow if isinstance(shadow, int) else 12))
        paste_any(cv, sh, X + 10, Y + 16)
    paste_any(cv, piece, X, Y)

def paste_any(cv, im, X, Y):
    W_, H_ = cv.size
    l, t = max(0, -X), max(0, -Y)
    r, b = min(im.size[0], W_ - X), min(im.size[1], H_ - Y)
    if r <= l or b <= t: return
    cv.alpha_composite(im.crop((l, t, r, b)), (X + l, Y + t))

def cluster(cv, cx, cy, R, imgs, seed=1, rays=9, rings=(0, .16, .38, .62, .84, 1.0), explode=40, spin=9,
            drop=0.18, img_center=(0.5, 0.5), choose=None, aspect=1.0, gap=3.0):
    """Shattered picture: inner glass stays almost in place (thin cracks, tiny refraction shifts),
    the outer ring breaks off and flies outward."""
    rng = random.Random(seed * 7 + 3)
    bw_, bh_ = int(2 * R * aspect), int(2 * R)
    full = [cover(a, bw_, bh_, *img_center) for a in imgs]
    origin = (cx - bw_ / 2, cy - bh_ / 2)
    cells = shard_cells(R, rays, list(rings), seed)
    last = len(rings) - 2
    # soft drop shadow for the whole pane
    pane = Image.new("L", (bw_ + 80, bh_ + 80), 0)
    ImageDraw.Draw(pane).ellipse([40, 40, 40 + bw_, 40 + bh_], fill=150)
    sh = Image.new("RGBA", pane.size, (0, 0, 0, 0)); sh.putalpha(pane.filter(ImageFilter.GaussianBlur(30)))
    paste_any(cv, sh, int(origin[0] - 40 + 14), int(origin[1] - 40 + 24))
    order = sorted(cells, key=lambda c: c["ring"])
    for c in order:
        outer = c["ring"] == last
        if outer and rng.random() < drop: continue
        pts = [(p[0] * aspect + bw_ / 2, p[1] + bh_ / 2) for p in c["pts"]]
        if outer:
            push = explode * rng.uniform(0.5, 1.4); rot = rng.uniform(-spin, spin)
        else:
            push = gap * (c["ring"] + 1) * rng.uniform(0.7, 1.3); rot = rng.uniform(-0.6, 0.6)
        off = (push * math.cos(c["mid"]) * aspect, push * math.sin(c["mid"]))
        refr = (rng.randint(-5, 5), rng.randint(-5, 5)) if c["ring"] else (0, 0)
        k = choose(c, rng) if choose else 0
        draw_shard(cv, full[k], pts, origin, off, rot, refr=refr, shade=rng.uniform(0, 0.18),
                   shadow=10 if outer else False)

def shatter(cv, cx, cy, w, h, imgs, seed=1, n=70, impact=(0.62, 0.42), fly=0.35, choose=None,
            img_center=(0.5, 0.5), hole=0.035, gap=2.2, frame_n=None, prog=1.0):
    """A rectangular picture shattered from an impact point (Voronoi glass, radially denser near impact).
    Most of the pane stays in place with thin bright cracks; border shards break off and fall away."""
    rng = random.Random(seed); nrng = np.random.default_rng(seed)
    full = [cover(a, w, h, *img_center) for a in imgs]
    ix, iy = impact[0] * w, impact[1] * h
    diag = math.hypot(w, h)
    pts = []
    while len(pts) < n:
        if rng.random() < 0.8:
            r = (rng.random() ** 1.9) * diag * 0.75; a = rng.uniform(0, math.tau)
            x, y = ix + r * math.cos(a), iy + r * math.sin(a)
        else:
            x, y = rng.uniform(0, w), rng.uniform(0, h)
        if 1 < x < w - 1 and 1 < y < h - 1: pts.append((x, y))
    sub = cv2.Subdiv2D((0, 0, w, h))
    for p in pts: sub.insert((float(p[0]), float(p[1])))
    facets, centers = sub.getVoronoiFacetList([])
    rect = np.array([[0, 0], [w, 0], [w, h], [0, h]], np.float32)
    origin = (cx - w / 2, cy - h / 2)
    P = max(0.0, prog); e = 1 - (1 - min(P, 1)) ** 3
    if P <= 0:
        pane = Image.new("L", (w + 100, h + 100), 0); ImageDraw.Draw(pane).rectangle([50, 50, 50 + w, 50 + h], fill=170)
        sh = Image.new("RGBA", pane.size, (0, 0, 0, 0)); sh.putalpha(pane.filter(ImageFilter.GaussianBlur(28)))
        paste_any(cv, sh, int(origin[0] - 50 + 16), int(origin[1] - 50 + 26))
        paste_any(cv, Image.fromarray(full[0]).convert("RGBA"), int(origin[0]), int(origin[1])); return
    # pane shadow
    pane = Image.new("L", (w + 100, h + 100), 0); ImageDraw.Draw(pane).rectangle([50, 50, 50 + w, 50 + h], fill=170)
    sh = Image.new("RGBA", pane.size, (0, 0, 0, 0)); sh.putalpha(pane.filter(ImageFilter.GaussianBlur(28)))
    paste_any(cv, sh, int(origin[0] - 50 + 16), int(origin[1] - 50 + 26))
    shards = []
    for idx, (f, c) in enumerate(zip(facets, centers)):
        area, poly = cv2.intersectConvexConvex(np.asarray(f, np.float32), rect)
        if poly is None or area < 30: continue
        poly = poly.reshape(-1, 2)
        mx, my = poly[:, 0].mean(), poly[:, 1].mean()
        d = math.hypot(mx - ix, my - iy) / diag
        border = (poly[:, 0].min() < 1.5 or poly[:, 1].min() < 1.5 or poly[:, 0].max() > w - 1.5 or poly[:, 1].max() > h - 1.5)
        shards.append((d, border, poly, mx, my, idx))
    shards.sort(key=lambda s_: -s_[0] if s_[1] else s_[0])
    k_i = 0
    flying_list = []
    for d, border, poly, mx, my, idx in shards:
        if d < hole * e: continue
        ang = math.atan2(my - iy, mx - ix)
        if border and rng.random() < fly:
            flying_list.append((poly, ang, idx)); continue
        push = gap * (1 + 6 * d) * e
        off = (push * math.cos(ang), push * math.sin(ang))
        k = choose(idx, rng) if choose else 0
        rr, rf, sd = rng.uniform(-0.5, 0.5), (rng.randint(-4, 4), rng.randint(-4, 4)), rng.uniform(0, 0.16)
        draw_shard(cv, full[k], [tuple(p) for p in poly], origin, off, rr * e, edge_a=int(200 * min(1, P * 2.5)),
                   refr=(int(rf[0] * e), int(rf[1] * e)), shade=sd * e, shadow=False)
    for poly, ang, idx in flying_list:
        push = rng.uniform(26, 80); fall = rng.uniform(5, 40); rot = rng.uniform(-16, 16)
        drift = (P - 1) * 0.35 if P > 1 else 0.0          # keeps floating after the hit
        off = (push * (e + drift) * math.cos(ang), push * (e + drift) * math.sin(ang) + fall * (e + drift))
        k = choose(idx, rng) if choose else 0
        draw_shard(cv, full[k], [tuple(p) for p in poly], origin, off, rot * (e + drift), shade=0.08 * e, shadow=12)
    # glass dust at the impact point
    if e < 0.05: return
    dust = Image.new("RGBA", (220, 220), (0, 0, 0, 0)); dd = ImageDraw.Draw(dust)
    for _ in range(70):
        r_ = (rng.random() ** 2) * 90; a_ = rng.uniform(0, math.tau); s_ = rng.uniform(0.8, 3.2)
        x_, y_ = 110 + r_ * math.cos(a_), 110 + r_ * math.sin(a_)
        dd.ellipse([x_ - s_, y_ - s_, x_ + s_, y_ + s_], fill=(255, 255, 255, rng.randint(90, 230)))
    paste_any(cv, dust.filter(ImageFilter.GaussianBlur(0.6)), int(origin[0] + ix - 110), int(origin[1] + iy - 110))


def flying(cv, x, y, s, img, seed, rot=None):
    """a single loose shard (triangle-ish) carrying a piece of img, for transitions between slides"""
    rng = random.Random(seed)
    n = rng.choice([3, 4])
    pts = []
    for i in range(n):
        a = i * math.tau / n + rng.uniform(-0.5, 0.5); r = s * rng.uniform(0.55, 1.0)
        pts.append((s + r * math.cos(a), s + r * math.sin(a)))
    full = cover(img, 2 * s, 2 * s, rng.uniform(.3, .7), rng.uniform(.3, .7))
    draw_shard(cv, full, pts, (x - s, y - s), (0, 0), rng.uniform(-30, 30) if rot is None else rot)


# ---------------- background ----------------
_BG = None
def background():
    global _BG
    if _BG is not None: return _BG.copy()
    cv = Image.new("RGBA", (W, H), BLACK + (255,))
    # soft red haze bands behind the clusters (very subtle)
    a = np.zeros((H, W), np.float32)
    for x in [900, 3300, 5700, 7600, 9950]:
        yy, xx = np.ogrid[:H, :W]
        a += np.exp(-(((xx - x) / 900.0) ** 2 + ((yy - 800) / 700.0) ** 2)) * 0.18
    haze = np.zeros((H, W, 4), np.uint8); haze[..., 0] = 217; haze[..., 1] = 4; haze[..., 2] = 41
    haze[..., 3] = np.clip(a * 255, 0, 255).astype(np.uint8)
    cv.alpha_composite(Image.fromarray(haze, "RGBA"))
    _BG = cv.copy()
    return cv

def timeline(cv, y=1236):
    d = ImageDraw.Draw(cv)
    d.line([(60, y), (W - 60, y)], fill=(255, 255, 255, 60), width=2)
    stops = ["2020–21", "ԳԱՂԱՓԱՐ", "ԼՈԳԼԱՅՆ", "ԿԱՌՈՒՑՎԱԾՔ", "ԱՊՐԻԼ 2021", "ՆԿԱՐԱՀԱՆՈՒՄ", "15–19 ՀՈՒՆԻՍ", "148 ՍԵՐԻԱ", "2022", "ՔՈ ՀԵՐԹԸ"]
    for i, s in enumerate(stops):
        x = i * SW + 120
        d.line([(x - 60 if i else 60, y), (x, y)], fill=RED, width=4)
        d.ellipse([x - 11, y - 11, x + 11, y + 11], fill=RED if i else RED)
        text(cv, (x + 26, y + 11), s, "MSB", 26, (230, 230, 230), "ls", track=2)
        text(cv, (SW * (i + 1) - 64, y + 11), f"{i + 1:02d}/10", "MSB", 24, (120, 120, 120), "rs")

_GR = {}
def grain(cv, amt=9, seed=3):
    if seed not in _GR:
        rng = np.random.default_rng(seed)
        _GR[seed] = cv2.resize(rng.normal(0, 1, (H // 2, W // 2)).astype(np.float32), (W, H))[..., None]
    n = _GR[seed] * amt
    a = np.asarray(cv).astype(np.float32); a[..., :3] = np.clip(a[..., :3] + n, 0, 255)
    return Image.fromarray(a.astype(np.uint8), "RGBA")

def logo(width):
    png = cairosvg.svg2png(url=os.path.join(ENGINES, "logo", "maghakian-logo-horizontal-light.svg"), output_width=width)
    return Image.open(io.BytesIO(png)).convert("RGBA")

def pill(cv, x, y, s, size=30, bg=RED, fg=WHITE):
    f = font("MB", size); d = ImageDraw.Draw(cv); tw = d.textlength(s, font=f)
    d.rounded_rectangle([x, y, x + tw + 44, y + size + 30], radius=(size + 30) // 2, fill=bg)
    text(cv, (x + 22, y + 13), s, "MB", size, fg)


# ---------------- slides ----------------
_AS = None
def assets():
    global _AS
    if _AS is None:
        I = {n[:-4]: load(n) for n in os.listdir(os.path.join(HERE, "frames")) if n.endswith(".png")}
        for k in list(I):
            if k not in ("premiere",) and not k.startswith("wrap"): I[k] = grade(crop_wm(I[k]))
        hands = cv2.imread(os.path.join(HERE, "frames", "ani_hands.jpg"))[..., ::-1]
        paper = cv2.imread(os.path.join(HERE, "frames", "ani_paper.jpg"))[..., ::-1]
        mos = [cv2.imread(p)[..., ::-1] for p in sorted(glob.glob(os.path.join(HERE, "mosaic", "*.jpg")))]
        _AS = (I, hands, paper, mos)
    return _AS


def build(first_only=False, prog=1.0, reveal=99.0):
    cv = background()
    I, hands, paper, mos = assets()

    CY = 915   # image zone centre (text zone above, timeline below)
    # 01 — hook: the trio key art shatters across the 1|2 seam
    shatter(cv, 740, CY, 900, 500, [I["trio"]], seed=11, n=80, impact=(0.88, 0.35), img_center=(0.5, 0.45), prog=prog)
    x = 80
    lines = [("ԴԵՊՔ · «ԲԵԿՈՐՆԵՐ» · ՇԱՆԹ", 110, "MSB", 28, (220, 220, 220), 3), ("ԱՊՐԻԼԻՆ՝", 165, "BB", 128, WHITE, 0),
             ("ԴԱՏԱՐԿ ԷՋ։", 283, "BB", 128, WHITE, 0), ("ՀՈՒՆԻՍԻՆ՝", 401, "BB", 128, RED, 0), ("ԵԹԵՐ։", 519, "BB", 128, RED, 0)]
    for li, (s_, y_, k_, z_, c_, tr_) in enumerate(lines):
        if reveal >= li: text(cv, (x, y_), s_, k_, z_, c_, track=tr_)
    if reveal >= 5: text(cv, (x + 330, 560), "Թերթիր՝ ինչպես եղավ  →", "MB", 34, WHITE)
    if first_only:
        timeline(cv); return grain(cv)

    # 02 — idea born while «Երկուսով» was on air
    o = SW * 1
    shatter(cv, o + 600, CY, 880, 500, [I["tv_flag"]], seed=21, n=60, impact=(0.55, 0.38))
    para(cv, o + 80, 130, ["Գաղափարը ծնվեց,", "երբ եթերում դեռ", "«Երկուսով»-ն էր։"], "MXB", 62)
    para(cv, o + 80, 390, ["Շանթն ընտրեց այն,", "ու նույն թիմն անցավ նորին։"], "MM", 36, (210, 210, 210))

    # 03 — logline
    o = SW * 2
    shatter(cv, o + 540, CY, 900, 520, [I["selfie_c"]], seed=31, n=70, impact=(0.3, 0.7), img_center=(0.5, 0.42))
    text(cv, (o + 80, 130), "ԼՈԳԼԱՅՆԸ՝ ՄԵԿ ՏՈՂՈՎ", "MSB", 28, RED, track=3)
    para(cv, o + 80, 200, ["Երեք ընկերուհի", "հետպատերազմյան", "Հայաստանում։"], "MXB", 66)

    # 04 — structure: present + flashbacks (colour / black-and-white shards of the same frame)
    o = SW * 3
    shatter(cv, o + 540, CY, 900, 520, [I["selfie_c"], I["selfie_bw"]], seed=41, n=80, impact=(0.5, 0.45),
            img_center=(0.5, 0.42), choose=lambda i, r: i % 2)
    text(cv, (o + 80, 130), "ԿԱՌՈՒՑՎԱԾՔԸ", "MSB", 28, RED, track=3)
    para(cv, o + 80, 200, ["Ներկա + անցյալ"], "MXB", 66)
    para(cv, o + 80, 310, ["Ֆլեշբեքներում՝ նրանց երիտասարդությունը,", "որ կամաց-կամաց բացատրում է այսօրը։"], "MM", 34, (210, 210, 210))
    flying(cv, o + 1060, 1080, 95, hands, 7, rot=14)          # crosses the 4|5 seam

    # 05 — April 2021: the script
    o = SW * 4
    shatter(cv, o + 560, CY, 760, 560, [paper], seed=51, n=60, impact=(0.25, 0.3), img_center=(0.5, 0.36))
    text(cv, (o + 80, 110), "ԱՊՐԻԼ, 2021", "BB", 120, RED)
    para(cv, o + 80, 250, ["Անին նստում է սցենարի։"], "MXB", 58)
    para(cv, o + 80, 345, ["Զուգահեռ՝ ամառային ֆիլմի", "նկարահանում։"], "MM", 36, (210, 210, 210))
    pill(cv, o + 80, 470, "Սցենարիստ՝ Անի Մաղաքյան", 28)

    # 06 — page becomes frame
    o = SW * 5
    shatter(cv, o + 540, CY, 900, 520, [I["bandage"]], seed=61, n=70, impact=(0.42, 0.25))
    text(cv, (o + 80, 110), "ԷՋԻՑ՝ ԿԱԴՐ", "BB", 120, WHITE)
    para(cv, o + 80, 250, ["Սցենարի ամեն տողը", "հրապարակում դառնում է կադր։"], "MM", 38, (220, 220, 220))
    pill(cv, o + 80, 380, "Ռեժիսոր՝ Հայկ Վարդանյան", 28, bg=(40, 40, 40))

    # 07 — teaser & premiere
    o = SW * 6
    prem = I["premiere"]
    pc = Image.fromarray(cover(prem, 760, 330, 0.5, 0.55)).convert("RGBA")
    m = Image.new("L", pc.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, 759, 329], radius=18, fill=255); pc.putalpha(m)
    cv.alpha_composite(pc, (o + 160, 700))
    ImageDraw.Draw(cv).rounded_rectangle([o + 160, 700, o + 920, 1030], radius=18, outline=(255, 255, 255, 90), width=2)
    flying(cv, o + 1050, 760, 110, I["laugh"], 9, rot=-12)    # crosses the 7|8 seam
    flying(cv, o + 120, 1060, 80, I["red"], 13, rot=10)
    text(cv, (o + 80, 110), "15 ՀՈՒՆԻՍ՝ ԹԻԶԵՐ", "BB", 104, WHITE)
    text(cv, (o + 80, 225), "19 ՀՈՒՆԻՍ՝ ԵԹԵՐ", "BB", 104, RED)
    para(cv, o + 80, 370, ["Առաջին էջից մինչև պրեմիերա", "անցավ մոտ երկուսուկես ամիս։"], "MM", 38, (220, 220, 220))
    text(cv, (o + 160, 1050), "կադր՝ «Բեկորներ»-ի պաշտոնական թիզերից", "MM", 24, (150, 150, 150))

    # 08 — 148 episodes = 148 shards
    o = SW * 7
    shatter(cv, o + 540, CY + 20, 920, 560, mos, seed=71, n=160, impact=(0.5, 0.5), fly=0.25, hole=0.0, gap=1.6,
            choose=lambda i, r: i % len(mos))
    text(cv, (o + 80, 90), "148", "BB", 260, WHITE)
    text(cv, (o + 80, 340), "ՍԵՐԻԱ", "BB", 96, RED)
    text(cv, (o + 560, 200), "2021–2022", "MSB", 38, (220, 220, 220))
    para(cv, o + 560, 258, ["148 սերիա.", "ամեն բեկորում՝ մի կադր"], "MM", 30, (170, 170, 170))

    # 09 — wrap day
    o = SW * 8
    def polaroid(img, x, y, w, h, rot, cap):
        ph = Image.new("RGBA", (w + 36, h + 110), (246, 244, 238, 255))
        ph.alpha_composite(Image.fromarray(cover(img, w, h, 0.5, 0.5)).convert("RGBA"), (18, 18))
        d = ImageDraw.Draw(ph); f = font("MM", 26); ALL_TEXT.append((cap, "MM"))
        d.text((18, h + 46), cap, font=f, fill=GRAPH)
        ph = ph.rotate(rot, expand=True, resample=Image.BICUBIC)
        shadow = Image.new("RGBA", ph.size, (0, 0, 0, 0)); shadow.putalpha(ph.split()[3].point(lambda v: int(v * .6)))
        shadow = shadow.filter(ImageFilter.GaussianBlur(16))
        paste_any(cv, shadow, x + 16, y + 24); paste_any(cv, ph, x, y)
    def story(name):  # vertical phone story inside the 1280x720 frame (pillarboxed)
        a = load(name + ".png"); return a[60:660, 430:850]
    polaroid(story("wrap_crew"), o + 70, 560, 300, 430, 6, "վերջին օրը")
    polaroid(story("wrap_hug"), o + 390, 600, 300, 430, -5, "«The end»")
    polaroid(story("wrap_hug2"), o + 720, 540, 280, 400, 8, "")
    text(cv, (o + 80, 110), "2022", "BB", 120, RED)
    para(cv, o + 80, 250, ["Նկարահանման վերջին օրը։", "Գրկախառնություններ", "ու «The end»։"], "MXB", 48)

    # 10 — CTA
    o = SW * 9
    para(cv, o + 80, 110, ["Քո պատմությունն էլ", "կարող է սկսվել", "դատարկ էջից։"], "MXB", 60)
    text(cv, (o + 80, 380), "ԳՐԻՐ", "BB", 140, WHITE)
    f = font("BB", 170); d = ImageDraw.Draw(cv); tw = d.textlength("ՍՑԵՆԱՐ", font=f); ALL_TEXT.append(("ՍՑԵՆԱՐ", "BB"))
    bx, by = o + 80, 540
    d.rounded_rectangle([bx, by, bx + tw + 100, by + 220], radius=44, fill=RED)
    d.polygon([(bx + 70, by + 218), (bx + 140, by + 218), (bx + 60, by + 268)], fill=RED)
    d.text((bx + 50, by + 30), "ՍՑԵՆԱՐ", font=f, fill=WHITE)
    para(cv, o + 80, 850, ["մեկնաբանություններում,", "ու քայլերի հերթականությունը", "կուղարկենք Direct-ով։"], "MB", 38)
    flying(cv, o + 900, 720, 120, I["blue"], 17, rot=-18)
    lg = logo(300); cv.alpha_composite(lg, (o + SW - 70 - lg.width, 1080))

    timeline(cv)
    return grain(cv)


def glyph_check():
    from fontTools.ttLib import TTFont
    bad = []
    cache = {}
    for s, k in ALL_TEXT:
        if k not in cache: cache[k] = TTFont(os.path.join(FONTS, F[k])).getBestCmap()
        miss = {c for c in s if c not in " \n" and ord(c) not in cache[k]}
        if miss: bad.append((s, k, miss))
    return bad


if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "out"), exist_ok=True)
    pano = build().convert("RGB")
    pano.save(os.path.join(HERE, "out", "panorama.jpg"), quality=92)
    for i in range(N):
        pano.crop((i * SW, 0, (i + 1) * SW, SH)).save(os.path.join(HERE, "out", f"Bekorner_{i + 1:02d}.png"))
    pano.resize((W // 6, H // 6)).save(os.path.join(HERE, "out", "panorama_small.jpg"), quality=88)
    print("missing glyphs:", glyph_check() or "none")
