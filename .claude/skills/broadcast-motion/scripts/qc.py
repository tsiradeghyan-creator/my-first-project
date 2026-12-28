#!/usr/bin/env python3
"""Pre-check of a finished film. python3 qc.py film.mp4 [--for reels|tv] [--sheet out.png]
Needs ffmpeg/ffprobe and numpy. Measures format, loudness, true peak, black and frozen parts and flashes, and writes a contact
sheet with safe areas. The flash part follows the idea of ITU-R BT.1702-3; it is NOT an approved broadcast test. Exit code 1 on FAIL."""
import argparse, json, re, subprocess, sys
from pathlib import Path
import numpy as np

ap = argparse.ArgumentParser(); ap.add_argument("film"); ap.add_argument("--for", dest="use", choices=("reels", "tv"), default="reels"); ap.add_argument("--sheet")
a = ap.parse_args(); film = Path(a.film)
if not film.is_file(): sys.exit(f"no such file: {film}")
bad = 0
def say(level, what):
    global bad; bad += level == "FAIL"; print(f"{level:5} {what}")
def run(*c): return subprocess.run(c, capture_output=True, text=True)

info = run("ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(film))
if info.returncode: sys.exit(info.stderr.strip())
info = json.loads(info.stdout); V = next((s for s in info["streams"] if s["codec_type"] == "video"), None); has_a = any(s["codec_type"] == "audio" for s in info["streams"])
if not V: sys.exit("no video stream")
W, H = int(V["width"]), int(V["height"]); n, d = map(int, V["avg_frame_rate"].split("/")); fps = n / d; dur = float(info["format"]["duration"])
say("INFO", f"{W}x{H}, {fps:.3f} fps, {dur:.2f} s, {V['codec_name']}, colour {V.get('color_space', 'not tagged')}")
if a.use == "reels" and (W, H) != (1080, 1920): say("WARN", "a reel is normally 1080x1920")
if a.use == "tv" and W * 9 != H * 16: say("WARN", "not 16:9")
if a.use == "tv" and round(fps) not in (25, 50): say("WARN", "European TV is mostly 25 or 50 fps: ask for the delivery sheet")

if not has_a: say("WARN", "no sound")
else:
    t = run("ffmpeg", "-hide_banner", "-nostats", "-i", str(film), "-vn", "-af", "ebur128=peak=true", "-f", "null", "-").stderr
    end = t[t.rfind("Summary:"):]; I = float(re.search(r"I:\s+(-?[\d.]+|-inf) LUFS", end)[1]); P = float(re.search(r"Peak:\s+(-?[\d.]+|-?inf) dBFS", end)[1])
    S = max((float(x) for x in re.findall(r" S:\s*(-?[\d.]+)", t)), default=-99)
    lo, hi = (-23.5, -22.5) if a.use == "tv" else (-16, -13)
    say("OK" if lo <= I <= hi else ("FAIL" if a.use == "tv" else "WARN"), f"loudness {I:.1f} LUFS (wanted {lo} to {hi})")
    say("OK" if P <= -1 else "FAIL", f"true peak {P:.1f} dBTP (not above -1)")
    if a.use == "tv" and dur <= 120: say("OK" if S <= -18 else "FAIL", f"loudest short-term {S:.1f} LUFS (not above -18)")

t = run("ffmpeg", "-hide_banner", "-nostats", "-i", str(film), "-an", "-vf", "blackdetect=d=0.4:pix_th=0.05,freezedetect=n=-60dB:d=1", "-f", "null", "-").stderr
for m in re.finditer(r"black_start:([\d.]+) black_end:([\d.]+)", t): say("WARN", f"black from {float(m[1]):.2f} to {float(m[2]):.2f} s: wanted?")
for m in re.finditer(r"freeze_start: ([\d.]+)", t): say("WARN", f"still picture from {float(m[1]):.2f} s: wanted?")

# ---- flashes: per pixel, a change of 20 cd/m2 or more from the last extreme; a frame counts when over a quarter of the screen changes the same way
sw = 160; sh = max(2, round(sw * H / W / 2) * 2); size = sw * sh * 3
p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(film), "-an", "-vf", f"scale={sw}:{sh}:flags=area", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
class Track:
    """Alternating large-area changes of one signal."""
    def __init__(s, step, ceil): s.step, s.ceil, s.lo, s.hi, s.ev = step, ceil, None, None, []
    def add(s, x, f):
        if s.lo is None: s.lo, s.hi = x.copy(), x.copy(); return
        up = (x - s.lo >= s.step) & (s.lo < s.ceil); dn = (s.hi - x >= s.step) & (x < s.ceil); s.lo = np.where(up | dn, x, np.minimum(s.lo, x)); s.hi = np.where(up | dn, x, np.maximum(s.hi, x))
        for m, k in ((up, 1), (dn, -1)):
            if m.mean() > .25 and (not s.ev or s.ev[-1][1] != k): s.ev.append((f, k))
    def worst(s):
        fr = [f for f, _ in s.ev]; best = (0, 0)
        for i, f in enumerate(fr): c = sum(1 for g in fr[i:] if g - f < fps); best = max(best, (c, -f))
        return best[0], -best[1] / fps
lum, red = Track(20, 160), Track(20, 1e9); f = 0
while True:
    b = p.stdout.read(size)
    if len(b) < size: break
    x = np.frombuffer(b, np.uint8).reshape(sh, sw, 3).astype(np.float32); Y = x @ np.float32([.2126, .7152, .0722])
    lum.add(413.435 * (.002745 * Y + .0189623) ** 2.2, f)                       # approximate screen brightness, white = 200 cd/m2
    L = (x / 255) ** 2.2; sat = L[..., 0] / np.maximum(L.sum(2), 1e-4) >= .8; red.add(np.where(sat, np.maximum(0, L[..., 0] - L[..., 1] - L[..., 2]) * 320, 0), f); f += 1
p.wait()
if p.returncode or not f: say("FAIL", "the picture could not be decoded to the end")
for name, tr in (("brightness", lum), ("saturated red", red)):
    c, at = tr.worst(); say("FAIL" if c > 6 else "WARN" if c > 4 else "OK", f"{name}: at most {c} large changes in one second" + (f", from {at:.2f} s" if c else "") + " (limit 6 = three flashes)")

# ---- contact sheet with safe areas
out = Path(a.sheet) if a.sheet else film.with_name(film.stem + "-qc.png"); k = 24; cw = 240 if H > W else 400
if a.use == "tv": z = "drawbox=x=iw*.035:y=ih*.035:w=iw*.93:h=ih*.93:color=yellow:t=3,drawbox=x=iw*.05:y=ih*.05:w=iw*.9:h=ih*.9:color=cyan:t=3"
else: z = "drawbox=x=iw*.06:y=ih*.14:w=iw*.83:h=ih*.51:color=cyan:t=4,drawbox=x=0:y=ih*.833:w=iw:h=4:color=yellow:t=fill"
r = run("ffmpeg", "-v", "error", "-y", "-i", str(film), "-vf", f"fps={k / dur:.6f},{z},scale={cw}:-2,tile=8x3:padding=4", "-frames:v", "1", str(out))
say("INFO" if not r.returncode else "FAIL", f"sheet: {out} (cyan = text and faces inside, yellow = nothing important {'outside' if a.use == 'tv' else 'below'})" if not r.returncode else r.stderr.strip()[:200])
print("RESULT", "FAIL" if bad else "PASS (measured items only; look at the sheet)"); sys.exit(bool(bad))
