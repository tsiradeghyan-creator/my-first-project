"""Shared drawing / animation helpers for the «Ով ով է կինոյի հրապարակում» reel."""
import math, os, random
import numpy as np, cv2
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
W, H, FPS = 1080, 1920, 30
BLACK, WHITE, GRAPH, RED = (0, 0, 0), (255, 255, 255), (17, 17, 17), (217, 4, 41)
GREY = (150, 150, 150)

FONTS = {
    "BB": "Bebas-Arm.ttf", "MBk": "Montserratarm-Black.otf", "MXB": "Montserratarm-ExtraBold.otf",
    "MB": "Montserratarm-Bold.otf", "MSB": "Montserratarm-SemiBold.otf",
    "MM": "Montserratarm-Medium.otf", "MR": "Montserratarm-Regular.otf",
}


@lru_cache(None)
def font(key, size):
    return ImageFont.truetype(os.path.join(HERE, "fonts", FONTS[key]), int(size))


ALL_TEXT = set()

# ---------------- easing ----------------
def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))

def e_out_cubic(x): x = clamp(x); return 1 - (1 - x) ** 3
def e_out_expo(x): x = clamp(x); return 1 if x >= 1 else 1 - 2 ** (-10 * x)
def e_in_cubic(x): x = clamp(x); return x ** 3
def e_out_back(x, s=1.70158):
    x = clamp(x); x -= 1
    return x * x * ((s + 1) * x + s) + 1
def e_inout(x): x = clamp(x); return 0.5 - 0.5 * math.cos(math.pi * x)

# ---------------- text images ----------------
@lru_cache(None)
def T(text, fkey, size, fill=WHITE, track=0, stroke=0, stroke_fill=None):
    """Tight RGBA image of a text line."""
    ALL_TEXT.add((text, fkey))
    f = font(fkey, size)
    if track == 0:
        l, t, r, b = f.getbbox(text, stroke_width=stroke)
        im = Image.new("RGBA", (r - l + 4, b - t + 4), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.text((-l + 2, -t + 2), text, font=f, fill=fill, stroke_width=stroke,
               stroke_fill=stroke_fill if stroke_fill else fill)
        return im
    # tracked: draw char by char
    asc, desc = f.getmetrics()
    widths = [f.getlength(c) for c in text]
    tw = int(sum(widths) + track * (len(text) - 1)) + 8
    im = Image.new("RGBA", (tw, asc + desc + 8), (0, 0, 0, 0))
    d = ImageDraw.Draw(im); x = 4
    for c, w in zip(text, widths):
        d.text((x, 4), c, font=f, fill=fill); x += w + track
    return im.crop(im.getbbox()) if im.getbbox() else im


def fit(text, fkey, size, max_w, **kw):
    """Shrink size until the text fits max_w."""
    s = size
    while s > 10:
        im = T(text, fkey, int(s), **kw)
        if im.width <= max_w:
            return im
        s *= 0.95
    return T(text, fkey, int(s), **kw)


def put(cv, img, x, y, anchor="mm", scale=1.0, alpha=1.0, rot=0.0):
    if alpha <= 0.003 or scale <= 0.01:
        return
    im = img
    if abs(scale - 1) > 1e-3:
        im = im.resize((max(1, int(im.width * scale)), max(1, int(im.height * scale))), Image.LANCZOS)
    if abs(rot) > 0.05:
        im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
    if alpha < 0.999:
        a = im.getchannel("A").point(lambda v: int(v * alpha)); im = im.copy(); im.putalpha(a)
    w, h = im.size
    ax = {"l": 0, "m": w / 2, "r": w}[anchor[0]]
    ay = {"t": 0, "m": h / 2, "b": h}[anchor[1]]
    cv.alpha_composite(im, (int(round(x - ax)), int(round(y - ay))))


# ---------------- music grid ----------------
BPM = 93.612
BEAT = 60.0 / BPM          # 0.6409 s (Epic Symphonic Dubstep, SoundFlakes)
def qb(t, div=2):
    """Snap a scene-local time to the 1/div-beat grid (scenes start on beats)."""
    g = BEAT / div
    return round(t / g) * g


# ---------------- sound-event registry ----------------
class Reg:
    def __init__(self):
        self.events = set(); self.offset = 0.0
    def add(self, t, kind):
        self.events.add((round(self.offset + t, 3), kind))
REG = Reg()


def anim(cv, t, t0, img, x, y, kind="pop", anchor="mm", t1=None, sfx=None, rot=0.0, dur=None):
    """Draw img with an entrance animation starting at t0 (scene time)."""
    t0 = qb(t0, 1 if kind == "stamp" else 2)
    if t1 is not None: t1 = qb(t1, 2)
    if sfx:
        REG.add(t0, sfx)
    if t < t0 or (t1 is not None and t >= t1):
        return
    u = t - t0
    if kind == "pop":
        d = dur or 0.22
        sc = 0.6 + 0.4 * e_out_back(u / d, 2.2); a = clamp(u / 0.06)
        put(cv, img, x, y, anchor, sc, a, rot)
    elif kind == "stamp":
        d = dur or 0.16
        sc = 1 + 1.2 * (1 - e_out_expo(u / d)); a = clamp(u / 0.05)
        sh = 10 * math.exp(-u * 18) * math.sin(u * 90)
        put(cv, img, x + sh, y, anchor, sc, a, rot)
    elif kind == "left":
        d = dur or 0.26
        k = e_out_expo(u / d); put(cv, img, x - (1 - k) * 260, y, anchor, 1, clamp(u / 0.08), rot)
    elif kind == "right":
        d = dur or 0.26
        k = e_out_expo(u / d); put(cv, img, x + (1 - k) * 260, y, anchor, 1, clamp(u / 0.08), rot)
    elif kind == "up":
        d = dur or 0.26
        k = e_out_expo(u / d); put(cv, img, x, y + (1 - k) * 120, anchor, 1, clamp(u / 0.08), rot)
    elif kind == "cut":
        put(cv, img, x, y, anchor, 1, 1, rot)
    elif kind == "fade":
        put(cv, img, x, y, anchor, 1, clamp(u / (dur or 0.3)), rot)


def typed(cv, t, t0, t1, text, fkey, size, fill, x, y, caret=True, sfx="type"):
    """Typewriter reveal between t0..t1, left-anchored at (x, y top)."""
    n = len(text)
    for i in range(n):
        REG.add(t0 + (t1 - t0) * i / n, sfx)
    if t < t0:
        return
    k = n if t >= t1 else int(n * (t - t0) / (t1 - t0)) + 1
    k = min(n, k)
    full = T(text, fkey, size, fill)
    part = T(text[:k], fkey, size, fill) if k < n else full
    put(cv, part, x, y, "lt")
    if caret and (t < t1 + 0.6 and int(t * 4) % 2 == 0 or t < t1):
        d = ImageDraw.Draw(cv)
        cx = x + part.width + 8
        d.rectangle([cx, y + 6, cx + 10, y + full.height - 4], fill=RED)


# ---------------- footage ----------------
class Clip:
    def __init__(self, name):
        self.path = os.path.join(HERE, "shots", name + ".mp4")
        cap = cv2.VideoCapture(self.path); self.frames = []
        while True:
            ok, fr = cap.read()
            if not ok: break
            self.frames.append(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB))
        cap.release()
    def at(self, t):
        i = min(len(self.frames) - 1, max(0, int(t * FPS)))
        return self.frames[i]

CLIPS = {}
def clip(name):
    if name not in CLIPS: CLIPS[name] = Clip(name)
    return CLIPS[name]


def zoom(arr, s, cx=0.5, cy=0.5):
    """Center zoom of an RGB array by factor s (>=1)."""
    if s <= 1.0001: return arr
    h, w = arr.shape[:2]; nw, nh = int(w / s), int(h / s)
    x0 = int(clamp(cx * w - nw / 2, 0, w - nw)); y0 = int(clamp(cy * h - nh / 2, 0, h - nh))
    return cv2.resize(arr[y0:y0 + nh, x0:x0 + nw], (w, h), interpolation=cv2.INTER_LINEAR)


def darken(arr, k):
    return (arr.astype(np.float32) * (1 - k)).astype(np.uint8)


def red_only(arr):
    """Black & white except saturated reds (brand accent treatment)."""
    hsv = cv2.cvtColor(arr, cv2.COLOR_RGB2HSV)
    hch, s, v = hsv[..., 0].astype(np.int16), hsv[..., 1], hsv[..., 2]
    m = (((hch < 9) | (hch > 168)) & (s > 90) & (v > 50)).astype(np.float32)
    m = cv2.GaussianBlur(m, (0, 0), 3)[..., None]
    g = cv2.cvtColor(cv2.cvtColor(arr, cv2.COLOR_RGB2GRAY), cv2.COLOR_GRAY2RGB).astype(np.float32)
    g = np.clip((g - 128) * 1.15 + 128, 0, 255)
    return (g * (1 - m) + arr.astype(np.float32) * m).astype(np.uint8)


def to_cv(arr):
    return Image.fromarray(arr).convert("RGBA")


_GRAIN = None
def grain(cv, t, amt=10):
    global _GRAIN
    if _GRAIN is None:
        rng = np.random.default_rng(7)
        _GRAIN = [cv2.resize(rng.normal(0, 1, (H // 2, W // 2)).astype(np.float32), (W, H)) for _ in range(6)]
    a = np.asarray(cv).astype(np.float32)
    g = _GRAIN[int(t * FPS) % 6][..., None] * amt
    a[..., :3] = np.clip(a[..., :3] + g, 0, 255)
    return Image.fromarray(a.astype(np.uint8), "RGBA")


def vignette(cv, k=0.45):
    global _VIG
    try: v = _VIG
    except NameError:
        y, x = np.ogrid[:H, :W]
        r = np.sqrt(((x - W / 2) / (W / 2)) ** 2 + ((y - H / 2) / (H / 2)) ** 2)
        v = np.clip(1 - (r - 0.55) * 0.9, 0, 1).astype(np.float32)[..., None]
        globals()["_VIG"] = v
    a = np.asarray(cv).astype(np.float32)
    a[..., :3] = a[..., :3] * (1 - k + k * v)
    return Image.fromarray(a.astype(np.uint8), "RGBA")


# ---------------- shared chrome ----------------
SECTIONS = 10

def tag(cv, t, text, idx, dark=True):
    """Progress line + section pill (top), like the info reel."""
    d = ImageDraw.Draw(cv)
    col = (255, 255, 255, 70) if dark else (17, 17, 17, 50)
    x0, x1, y = 90, W - 90, 118
    d.line([x0, y, x1, y], fill=col, width=3)
    p = x0 + (x1 - x0) * (idx - 1 + e_out_cubic(t / 0.6)) / SECTIONS
    d.line([x0, y, p, y], fill=RED, width=5)
    d.ellipse([p - 9, y - 9, p + 9, y + 9], fill=RED)
    im = T(text, "MSB", 34, WHITE if dark else GRAPH)
    pw, ph = im.width + 56, im.height + 30
    pill = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))
    pd = ImageDraw.Draw(pill)
    pd.rounded_rectangle([0, 0, pw - 1, ph - 1], radius=ph // 2,
                         fill=(0, 0, 0, 150) if dark else (255, 255, 255, 200),
                         outline=RED, width=3)
    pill.alpha_composite(im, (28, 15))
    put(cv, pill, W / 2, 200, "mm", 0.9 + 0.1 * e_out_back(t / 0.25), clamp(t / 0.12))


def role_line(cv, t, t0, role, desc, x, y, size=78, dark_box=True, kind="left", max_w=900):
    """Black label box with a role in Bebas + description under it."""
    r = fit(role, "BB", size, max_w - 60)
    box = Image.new("RGBA", (r.width + 60, r.height + 30), (0, 0, 0, 0))
    bd = ImageDraw.Draw(box)
    bd.rectangle([0, 0, box.width, box.height], fill=(0, 0, 0, 225) if dark_box else (255, 255, 255, 235))
    bd.rectangle([0, 0, 10, box.height], fill=RED)
    box.alpha_composite(r if dark_box else T(role, "BB", size, GRAPH), (36, 15))
    anim(cv, t, t0, box, x, y, kind, "lt")
    if desc:
        dsc = T(desc, "MM", 38, WHITE)
        sh = Image.new("RGBA", (dsc.width + 36, dsc.height + 20), (0, 0, 0, 170))
        sh.alpha_composite(dsc, (18, 10))
        anim(cv, t, t0 + 0.08, sh, x, y + box.height + 6, kind, "lt", sfx=None)
