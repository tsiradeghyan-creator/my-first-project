"""Decals and flat layouts for the logo film. Decals are RGBA and are laid over the 3D objects."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
F = HERE.parent / "fonts"
SRC = ROOT / ".claude/skills/director-desk/assets/maghakian_logo_light.png"
RED, BLACK, WHITE = (217, 4, 41), (0, 0, 0), (255, 255, 255)
LOGO_W = 0.66                       # frame width is 1.08 units, height 1.92


def bebas(s): return ImageFont.truetype(str(F / "Bebas-Arm.ttf"), s)
def mont(s, w="Medium"): return ImageFont.truetype(str(F / f"Montserratarm-{w}.otf"), s)


def logo(ink, tri=RED, width=None):
    """Signature in one ink with the triangle in its own colour. Returns full image and triangle-only image."""
    im = Image.open(SRC).convert("RGBA")
    a = np.asarray(im).astype(int)
    al = a[..., 3]
    ys, xs = np.where(al > 40)
    box = (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)
    red = (a[..., 0] - a[..., 2] > 60) & (al > 40)
    yy, xx = np.mgrid[:a.shape[0], :a.shape[1]]
    red &= (yy < 230) & (xx > 1000) & (xx < 1090)       # the "scripts" line has brown edge pixels: not the triangle
    ry, rx = np.where(red)
    zone = (yy >= ry.min() - 3) & (yy <= ry.max() + 3) & (xx >= rx.min() - 3) & (xx <= rx.max() + 3)
    full, only = np.zeros_like(a), np.zeros_like(a)
    full[..., :3] = ink
    full[zone, :3] = tri
    full[..., 3] = al
    only[..., :3] = tri
    only[..., 3] = np.where(zone, al, 0)
    out = [Image.fromarray(x.astype("uint8"), "RGBA").crop(box) for x in (full, only)]
    if width:
        out = [o.resize((width, round(o.height * width / o.width)), Image.LANCZOS) for o in out]
    return out


def decals(d):
    d = Path(d); d.mkdir(parents=True, exist_ok=True)
    logo(WHITE)[0].save(d / "logo_white.png")
    logo(BLACK)[0].save(d / "logo_black.png")
    logo(WHITE, WHITE)[0].save(d / "logo_mono.png")
    # title page, 1.30 x 1.84 units
    p = Image.new("RGBA", (1950, 2760), (0, 0, 0, 0)); q = ImageDraw.Draw(p); k = (25, 25, 25, 255)
    q.text((975, 700), "ՍՑԵՆԱՐ", font=mont(50, "SemiBold"), fill=k, anchor="mm")
    q.text((975, 1960), "1. ՏԵՍԱՐԱՆ", font=mont(40), fill=k, anchor="mm")
    q.text((975, 2025), "ՍՏՈՒԴԻԱ: ԳԻՇԵՐ", font=mont(40), fill=k, anchor="mm")
    p.save(d / "page.png")
    # slate face, 1.00 x 0.86 units
    s = Image.new("RGBA", (2000, 1720), (0, 0, 0, 0)); q = ImageDraw.Draw(s); w = (235, 235, 235, 255)
    for y in (400, 1290): q.line((70, y, 1930, y), fill=w, width=7)
    for x in (690, 1310): q.line((x, 1290, x, 1660), fill=w, width=7)
    q.rectangle((70, 60, 1930, 1660), outline=w, width=7)
    q.text((120, 105), "ՆԱԽԱԳԻԾ", font=mont(46), fill=w); q.text((120, 175), "48", font=bebas(215), fill=w)
    q.text((1880, 105), "ՍԵՐԻԱ", font=mont(46), fill=w, anchor="ra"); q.text((1880, 175), "2300+", font=bebas(215), fill=w, anchor="ra")
    for x, t, n in ((120, "ՏԵՍԱՐԱՆ", "1"), (740, "ԿԱԴՐ", "5"), (1360, "ԴՈՒԲԼ", "1")):
        q.text((x, 1330), t, font=mont(46), fill=w); q.text((x, 1400), n, font=bebas(250), fill=w)
    s.save(d / "slate.png")
    for n, up in (("sticks_top", 1), ("sticks_bottom", -1)):
        b = Image.new("RGB", (2000, 230), (12, 12, 12)); q = ImageDraw.Draw(b)
        for x in range(-200, 2300, 400):
            q.polygon([(x, 0), (x + 200, 0), (x + 200 + 150 * up, 230), (x + 150 * up, 230)], fill=(238, 238, 238))
        b.save(d / f"{n}.png")


def script_page(d):
    """Texture for the flying pages: a script page in monospace."""
    im = Image.new("RGB", (900, 1274), (244, 244, 242)); q = ImageDraw.Draw(im); f = ImageFont.truetype(str(ROOT / ".claude/skills/director-desk/fonts/FreeMono.ttf"), 30)
    T = ["1. ՆԵՐՔԻՆ. ՍԵՆՅԱԿ - ԳԻՇԵՐ", "", "Սեղանին դատարկ էջ է։ Լամպը", "միակ լույսն է սենյակում։", "", "            ՁԱՅՆ", "       Սկսենք։", "", "2. ԱՐՏԱՔԻՆ. ԲԱԿ - ԳԻՇԵՐ", "", "Բոլոր պատուհանները մութ են,", "մեկից բացի։", "", "            ՁԱՅՆ", "       Այնտեղ գրում են։"]
    for i in range(24): q.text((130, 120 + i * 44), T[i % len(T)] if i < 24 else "", font=f, fill=(20, 20, 20))
    im.save(Path(d) / "script.png")


def center(im, l):
    im.paste(l, ((im.width - l.width) // 2, (im.height - l.height) // 2), l)


def flat(kind, reveal=1.0):
    W, H = 1080, 1920
    px = round(LOGO_W * 1000)
    if kind == "white":
        im = Image.new("RGB", (W, H), WHITE); q = ImageDraw.Draw(im); g = (205, 205, 205)
        for i in range(1, 6): q.line((i * 180, 0, i * 180, H), fill=g, width=2)
        for i in range(0, 11): q.line((0, 60 + i * 180, W, 60 + i * 180), fill=g, width=2)
        f = mont(27, "SemiBold")
        q.text((192, 252), "1. ՏԵՍԱՐԱՆ", font=f, fill=BLACK); q.text((192, 290), "ՍՏՈՒԴԻԱ: ԳԻՇԵՐ", font=f, fill=BLACK)
        q.text((888, 1650), "ԵՐԵՎԱՆ", font=f, fill=BLACK, anchor="rs")
        center(im, logo(BLACK, width=px)[0]); return im
    im = Image.new("RGB", (W, H), BLACK); q = ImageDraw.Draw(im)
    if kind == "numbers":
        q.text((90, 640), "48", font=bebas(560), fill=WHITE, anchor="ls")
        q.text((95, 700), "ՆԱԽԱԳԻԾ", font=mont(34, "SemiBold"), fill=WHITE, anchor="ls")
        q.text((990, 1630), "2300+", font=bebas(420), fill=WHITE, anchor="rs")
        q.text((985, 1690), "ՍԵՐԻԱ", font=mont(34, "SemiBold"), fill=WHITE, anchor="rs")
        center(im, logo(WHITE, width=px)[0]); return im
    full, tri = logo(WHITE, width=px)
    if reveal > 0:
        a = np.asarray(full).copy(); x = np.arange(full.width)
        edge = reveal * (full.width + 60)
        a[..., 3] = (a[..., 3] * np.clip((edge - x) / 60, 0, 1)).astype("uint8")
        center(im, Image.fromarray(a, "RGBA"))
    center(im, tri)
    return im
