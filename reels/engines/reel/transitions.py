"""Seam transitions, centred on the cut. a, b: RGB uint8 arrays (H, W, 3); p in [0, 1]."""
import math
import numpy as np, cv2
from engine import W, H, RED, e_inout, e_in_cubic, e_out_cubic, clamp

RED_BGR = np.array(RED, np.uint8)


def _shift(img, dx, dy):
    out = np.zeros_like(img)
    h, w = img.shape[:2]
    xs, xd = (0, dx) if dx >= 0 else (-dx, 0)
    ys, yd = (0, dy) if dy >= 0 else (-dy, 0)
    cw, ch = w - abs(dx), h - abs(dy)
    if cw > 0 and ch > 0:
        out[yd:yd + ch, xd:xd + cw] = img[ys:ys + ch, xs:xs + cw]
    return out


def _mblur(img, length, horizontal):
    k = int(length) | 1
    if k < 3: return img
    ker = np.zeros((k, k), np.float32)
    if horizontal: ker[k // 2, :] = 1.0 / k
    else: ker[:, k // 2] = 1.0 / k
    return cv2.filter2D(img, -1, ker)


def flash(a, b, p, **_):
    base = (a if p < 0.5 else b).astype(np.float32)
    w = max(0.0, 1 - abs(p - 0.5) * 2) ** 1.4 * 0.96
    return np.clip(base * (1 - w) + 255 * w, 0, 255).astype(np.uint8)


def whip(a, b, p, dir="left", **_):
    s = e_inout(p)
    speed = math.sin(math.pi * p)            # 0 -> 1 -> 0
    horizontal = dir in ("left", "right")
    L = W if horizontal else H
    sign = {"left": -1, "right": 1, "up": -1, "down": 1}[dir]
    off = int(s * L) * sign
    other = off - sign * L
    if horizontal:
        comp = _shift(a, off, 0) + _shift(b, other, 0)
    else:
        comp = _shift(a, 0, off) + _shift(b, 0, other)
    return _mblur(comp, 4 + 150 * speed, horizontal)


def iris(a, b, p, c=(540, 960), **_):
    r = e_in_cubic(p) * math.hypot(max(c[0], W - c[0]), max(c[1], H - c[1])) * 1.02
    out = a.copy()
    if r > 1:
        m = np.zeros((H, W), np.uint8)
        cv2.circle(out, c, int(r) + 6, (255, 255, 255), 10, cv2.LINE_AA)
        cv2.circle(m, c, int(r), 255, -1, cv2.LINE_AA)
        mk = (m > 127)
        out[mk] = b[mk]
    return out


def portal(a, b, p, rect=(128, 778, 452, 1182), **_):
    k = e_inout(p)
    x0, y0, x1, y1 = rect
    X0, Y0 = int(x0 * (1 - k)), int(y0 * (1 - k))
    X1, Y1 = int(x1 + (W - x1) * k), int(y1 + (H - y1) * k)
    out = (a.astype(np.float32) * (1 - 0.55 * k)).astype(np.uint8)
    # outside world zooms with the window (portal feel)
    z = 1 + 1.4 * k
    if z > 1.001:
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        M = np.float32([[z, 0, cx - z * cx], [0, z, cy - z * cy]])
        out = cv2.warpAffine(out, M, (W, H))
    ww, hh = max(2, X1 - X0), max(2, Y1 - Y0)
    # crop b to the window aspect, then fit
    ar = ww / hh
    bh = H; bw = int(bh * ar)
    if bw > W: bw = W; bh = int(bw / ar)
    bx, by = (W - bw) // 2, (H - bh) // 2
    win = cv2.resize(b[by:by + bh, bx:bx + bw], (ww, hh), interpolation=cv2.INTER_AREA)
    out[Y0:Y0 + hh, X0:X0 + ww] = win[:max(0, min(hh, H - Y0)), :max(0, min(ww, W - X0))]
    if k < 0.98:
        cv2.rectangle(out, (X0 - 6, Y0 - 6), (X0 + ww + 6, Y0 + hh + 6), (255, 255, 255), 12)
    return out


def paper(a, b, p, **_):
    k = e_out_cubic(p) if p > 0.5 else e_in_cubic(p) * 0.5 / max(e_in_cubic(0.5), 1e-6) * 0.5
    k = e_inout(p)
    y = int((1 - k) * H)
    out = _shift((a.astype(np.float32) * (1 - 0.6 * k)).astype(np.uint8), 0, -int(0.18 * H * k))
    if y < H:
        out[y:] = b[:H - y]
        # shadow on the paper edge
        sh = np.linspace(0.55, 1, 40, dtype=np.float32)[:, None, None]
        y0 = max(0, y - 40)
        seg = out[y0:y].astype(np.float32)
        out[y0:y] = (seg * sh[-seg.shape[0]:]).astype(np.uint8) if seg.shape[0] else out[y0:y]
    return out


def zoom(a, b, p, **_):
    if p < 0.5:
        k = e_in_cubic(p * 2); img, z, bl = a, 1 + 1.6 * k, k * 30
    else:
        k = 1 - e_out_cubic((p - 0.5) * 2); img, z, bl = b, 1 + 0.35 * k, k * 24
    M = np.float32([[z, 0, W / 2 - z * W / 2], [0, z, H / 2 - z * H / 2]])
    out = cv2.warpAffine(img, M, (W, H))
    if bl > 0.8:
        out = cv2.GaussianBlur(out, (0, 0), bl)
    w = max(0.0, 1 - abs(p - 0.5) * 2) ** 2 * 0.35
    return np.clip(out.astype(np.float32) * (1 - w) + 255 * w, 0, 255).astype(np.uint8)


_LEAK = None
def leak(a, b, p, **_):
    global _LEAK
    if _LEAK is None:
        yy, xx = np.mgrid[:H, :W].astype(np.float32)
        r = np.sqrt(((xx - 540) / 900) ** 2 + ((yy - 380) / 1300) ** 2)
        g = np.clip(1.25 - r, 0, 1) ** 1.3
        _LEAK = (g[..., None] * np.array([255, 232, 196], np.float32)[None, None, :])
    base = (a if p < 0.5 else b).astype(np.float32)
    w = math.sin(math.pi * p) ** 1.1
    ov = _LEAK * w * 1.4
    return np.clip(255 - (255 - base) * (255 - np.clip(ov, 0, 255)) / 255, 0, 255).astype(np.uint8)


def glitch(a, b, p, frame=0, **_):
    base = (a if p < 0.5 else b).copy()
    st = math.sin(math.pi * p)
    rng = np.random.default_rng(1000 + frame)
    k = int(36 * st)
    if k:
        r = np.roll(base[..., 0], k, axis=1); bl = np.roll(base[..., 2], -k, axis=1)
        base[..., 0], base[..., 2] = r, bl
    for _ in range(int(14 * st)):
        y = int(rng.uniform(0, H - 40)); h = int(rng.uniform(12, 120)); dx = int(rng.uniform(-1, 1) * 160 * st)
        base[y:y + h] = np.roll(base[y:y + h], dx, axis=1)
    if st > 0.6:
        y = int(rng.uniform(0, H - 30)); base[y:y + int(rng.uniform(6, 26))] = RED_BGR
    return base


def stripes(a, b, p, **_):
    n = 8; sh = H // n
    out = a.copy()
    for i in range(n):
        pi = clamp((p - i * 0.06) / 0.55)
        if pi <= 0: continue
        k = e_out_cubic(pi)
        dx = int((1 - k) * W) * (-1 if i % 2 == 0 else 1)
        y0, y1 = i * sh, (i + 1) * sh if i < n - 1 else H
        out[y0:y1] = _shift(b[y0:y1], dx, 0) + (_shift(a[y0:y1], dx + (W if dx < 0 else -W), 0) if dx else 0)
    return out


def wipe(a, b, p, **_):
    x = int(e_inout(p) * W)
    out = a.copy()
    if x > 0: out[:, :x] = b[:, :x]
    cv2.rectangle(out, (x - 4, 0), (x + 4, H), (int(RED[0]), int(RED[1]), int(RED[2])), -1)
    pts = np.array([[x - 22, 0], [x + 22, 0], [x, 34]], np.int32)
    cv2.fillPoly(out, [pts], (int(RED[0]), int(RED[1]), int(RED[2])))
    return out


FUNCS = {"flash": flash, "whip": whip, "iris": iris, "portal": portal, "paper": paper, "zoom": zoom,
         "leak": leak, "glitch": glitch, "stripes": stripes, "wipe": wipe}
