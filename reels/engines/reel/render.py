"""Render the beat-locked edit: global timeline with seam transitions centred on each cut.
usage: python render.py preview            -> key frames + transition midpoints
       python render.py render [scene...]  -> scene mp4s + concat + events.json
"""
import sys, os, json, subprocess
import numpy as np
from PIL import Image
import engine
from engine import W, H, FPS, REG, ALL_TEXT
from scenes import SCENES, TRANSITIONS
from transitions import FUNCS

OUT = os.path.join(engine.HERE, "out"); os.makedirs(OUT, exist_ok=True)
STARTS = []
acc = 0.0
for _n, _d, _f in SCENES:
    STARTS.append(acc); acc += _d
TOTAL = acc
# frame-exact boundaries
FSTART = [int(round(s * FPS)) for s in STARTS] + [int(round(TOTAL * FPS))]


def scene_frame(k, fidx):
    """RGB array of scene k at global frame fidx (may lie outside the scene)."""
    REG.offset = FSTART[k] / FPS
    t = max(0.0, (fidx - FSTART[k]) / FPS)
    return np.asarray(SCENES[k][2](t).convert("RGB"))


def camera_fx(fr, fidx):
    """Impact camera: shake + punch-in + RGB split after every 'boom' (trailer-style slam, few per film)."""
    import cv2, math
    ft = fidx / FPS
    amp = 0.0
    for (te, kind) in REG.events:
        if kind in ("boom", "braam", "end"):
            d = ft - te
            if 0 <= d < 0.4: amp = max(amp, math.exp(-d * 11))
    if amp < 0.02: return fr
    h, w = fr.shape[:2]; d = -math.log(amp) / 11
    dx = 16 * amp * math.sin(d * 95); dy = 11 * amp * math.cos(d * 71)
    s = 1 + 0.035 * amp
    M = np.float32([[s, 0, (1 - s) * w / 2 + dx], [0, s, (1 - s) * h / 2 + dy]])
    out = cv2.warpAffine(fr, M, (w, h), borderMode=cv2.BORDER_REFLECT)
    k = int(round(10 * amp))
    if k:
        out = out.copy()
        out[:, k:, 0] = out[:, :-k, 0].copy(); out[:, :-k, 2] = out[:, k:, 2].copy()
    return out


def global_frame(fidx):
    return camera_fx(_global_frame(fidx), fidx)


def _global_frame(fidx):
    k = max(i for i in range(len(SCENES)) if FSTART[i] <= fidx)
    # seam at the start of k
    for seam in (k, k + 1):
        if 1 <= seam < len(SCENES):
            typ, L, prm = TRANSITIONS[seam - 1]
            if L <= 0: continue
            cut = FSTART[seam]; a0 = cut - L // 2
            if a0 <= fidx < a0 + L:
                p = (fidx - a0 + 0.5) / L
                A = scene_frame(seam - 1, fidx)
                Bf = scene_frame(seam, fidx)
                return FUNCS[typ](A, Bf, p, frame=fidx, **prm)
    return scene_frame(k, fidx)


def preview():
    picks = []
    for k, (name, d, f) in enumerate(SCENES):
        picks.append((name, FSTART[k] + int((FSTART[k + 1] - FSTART[k]) * 0.8)))
    for i, (typ, L, prm) in enumerate(TRANSITIONS):
        if L: picks.append((f"tr{i+1}_{typ}", FSTART[i + 1] - L // 4))
    thumbs = []
    for name, fi in picks:
        im = Image.fromarray(global_frame(fi)); im.save(os.path.join(OUT, f"pv_{name}.jpg"), quality=85)
        thumbs.append(im.resize((216, 384)))
    cols = 8
    for r in range((len(thumbs) + cols - 1) // cols):
        sheet = Image.new("RGB", (cols * 222 + 6, 396), (40, 40, 40))
        for c, th in enumerate(thumbs[r * cols:(r + 1) * cols]):
            sheet.paste(th, (6 + c * 222, 6))
        sheet.save(os.path.join(OUT, f"preview_{r}.jpg"), quality=90)
    print("preview frames", len(picks))


def render(only=None):
    files = []
    for k, (name, dur, fn) in enumerate(SCENES):
        path = os.path.join(OUT, f"{name}.mp4"); tmp = os.path.join(OUT, f"{name}.tmp.mp4")
        files.append(path)
        f0, f1 = FSTART[k], FSTART[k + 1]
        if only and name not in only and os.path.exists(path):
            continue
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                              "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast",
                              "-pix_fmt", "yuv420p", "-r", str(FPS), tmp], stdin=subprocess.PIPE)
        for fi in range(f0, f1):
            p.stdin.write(global_frame(fi).tobytes())
        p.stdin.close()
        if p.wait() == 0: os.replace(tmp, path)
        else: raise SystemExit(f"ffmpeg failed on {name}")
        print("done", name, flush=True)
    # collect every sound event cheaply (one pass of each scene at coarse steps is not enough for
    # anim registration, so call each scene at its start: registration is unconditional per call)
    for k, (name, dur, fn) in enumerate(SCENES):
        REG.offset = FSTART[k] / FPS
        for frac in (0.0, 0.5, 0.99):
            fn(dur * frac)
    with open(os.path.join(OUT, "concat.txt"), "w") as f:
        for p_ in files: f.write(f"file '{p_}'\n")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", os.path.join(OUT, "concat.txt"),
                    "-c", "copy", os.path.join(OUT, "video_only.mp4")], check=True)
    seams = [{"t": FSTART[i + 1] / FPS, "type": TRANSITIONS[i][0], "frames": TRANSITIONS[i][1]} for i in range(len(TRANSITIONS))]
    json.dump({"events": sorted(REG.events), "duration": FSTART[-1] / FPS, "starts": [f / FPS for f in FSTART[:-1]],
               "seams": seams, "beat": engine.BEAT}, open(os.path.join(OUT, "events.json"), "w"), indent=0)
    print("events", len(REG.events), "duration", FSTART[-1] / FPS)


def glyph_check():
    from fontTools.ttLib import TTFont
    bad = []
    for text, fk in ALL_TEXT:
        cm = TTFont(os.path.join(engine.HERE, "fonts", engine.FONTS[fk])).getBestCmap()
        miss = {c for c in text if c not in " \n" and ord(c) not in cm}
        if miss: bad.append((text, fk, miss))
    print("missing glyphs:", bad or "none")


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "preview"
    if mode == "preview": preview()
    else: render(sys.argv[2:] or None)
    glyph_check()
