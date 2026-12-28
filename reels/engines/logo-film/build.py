"""Cut the logo film. python build.py <render_dir> <out_dir>   (render_dir: PNGs from objects.py)
180 frames at 30 fps, hard cuts, signature locked in the centre, sound on every cut. Needs numpy, pillow, ffmpeg."""
import json, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image
import art

R, OUT = Path(sys.argv[1]), Path(sys.argv[2]); OUT.mkdir(parents=True, exist_ok=True)
FPS, N, SR = 30, 180, 48000
AUD = Path(__file__).resolve().parent.parent / "reel/audio"
A = lambda im: np.asarray(im.convert("RGB")).astype(np.float32)
cache = {}
def png(n):
    if n not in cache: cache[n] = A(Image.open(R / f"{n}.png"))
    return cache[n]
def moving(name, k):                       # light sweep rendered on every second frame, neighbours blended
    keys = [0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 19]
    if k in keys: return png(f"{name}-{k:02d}")
    return (png(f"{name}-{k-1:02d}") + png(f"{name}-{k+1:02d}")) / 2
def lamp(k):
    p = [0, .25, 0, .9, .35, 1, 1.12, 1.05]; e = p[k] if k < len(p) else 1
    lin = (png("light-19") / 255) ** 2.2 * e
    return np.clip(lin, 0, 1) ** (1 / 2.2) * 255
white, nums, full, tri = (A(art.flat(*a)) for a in (("white",), ("numbers",), ("open", 1), ("open", 0)))
def frame(f):
    if f < 20: return A(art.flat("open", max(0, (f - 5) / 12) if f > 5 else 0)) if f < 18 else full
    if f < 30: return white
    if f < 40: return nums
    if f < 60: return moving("page", f - 40)
    if f < 80: return png(f"slate-{min(f - 60, 6):02d}")
    if f < 100: return moving("chair", f - 80)
    if f < 120: return moving("book", f - 100)
    if f < 140: return lamp(f - 120)
    return full if f < 174 else tri

def load(d, n):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(AUD / d / n), "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()
L = N * SR // FPS; mix = np.zeros((L, 2), np.float32)
peaks = {a["file"]: a["analysis"]["energy_peak_seconds"] for d in ("sfx", "sfx2") for a in json.load(open(AUD / d / "audio-manifest.json"))["assets"]}
def put(d, n, f, gain, length=None, fade=.08):
    x = load(d, n); x /= max(1e-6, np.abs(x).max()); s = int((f / FPS - peaks[n]) * SR)
    if s < 0: x = x[-s:]; s = 0
    if length: x = x[:int((peaks[n] + length) * SR)]
    m = min(len(x), int(fade * SR)); x[-m:] *= np.linspace(1, 0, m)[:, None]
    x = x[:max(0, L - s)]; mix[s:s + len(x)] += x * gain
H, H2 = "fs-408141.mp3", "fs-671306.mp3"
T1, T2 = "fs-879272.mp3", "fs-96137.mp3"
def hit(f, g, tail=None, length=.42):                   # dry thud on the frame, low tail under it
    put("sfx2", T1, f, g); put("sfx2", T2, f, g * .6)
    if tail: put("sfx2", tail, f, g * .5, length, .3)
bed = load("sfx", "fs-856174.mp3"); bed = bed[int(.9 * SR):int(2.4 * SR)]; bed /= np.abs(bed).max()      # low rumble, no holes
xf = int(.3 * SR); r = np.linspace(0, 1, xf)[:, None]
loop = bed[:-xf].copy(); loop[:xf] = bed[:xf] * r + bed[-xf:] * (1 - r)
mix += np.tile(loop, (L // len(loop) + 1, 1))[:L] * .05
hit(0, .55, H2); put("sfx", "fs-464302.mp3", 14, .22, .2)
hit(20, .6); hit(30, .6)
hit(40, .6, H); put("sfx", "fs-464302.mp3", 43, .3, .3)
hit(60, .45); put("sfx", "fs-484323.mp3", 64, 1.0); put("sfx2", H, 64, .3, .5, .3)
hit(80, .6, H)
hit(100, .8, H2)
for f in (121, 123, 125): put("sfx", "fs-348225.mp3", f, .6)
put("sfx2", "fs-148930.mp3", 139, .35, .03, .03)
hit(140, 1.0, H2, 1.3); put("sfx2", "fs-754422.mp3", 140, .7, 1.3, .5)
for f in (20, 30, 40, 60, 64, 80, 100, 140):            # two quiet frames before a hit make the hit
    b = f * SR // FPS; n = 2 * SR // FPS; mix[b - n:b - 240] *= np.linspace(.6, .2, n - 240)[:, None]
mix[-int(.12 * SR):] *= np.linspace(1, 0, int(.12 * SR))[:, None]
mix = np.tanh(mix * 1.1)
RAW = ["-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", str(OUT / "mix.f32")]
for _ in range(3):                                      # one fixed gain to -14 LUFS, so the hits keep their proportions
    (OUT / "mix.f32").write_bytes(mix.astype("<f4").tobytes())
    log = subprocess.run(["ffmpeg", "-hide_banner", *RAW, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    lufs = float(log.rsplit("I:", 1)[1].split("LUFS")[0]); mix = np.tanh(mix * 10 ** ((-14 - lufs) / 20) / .8) * .8
(OUT / "mix.f32").write_bytes(mix.astype("<f4").tobytes())

mp4 = OUT / "maghakian-logo-6s.mp4"
p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", "30", "-i", "-",
    *RAW,
    "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
    "-c:v", "libx264", "-preset", "medium", "-crf", "14", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "-t", "6", "-movflags", "+faststart", str(mp4)], stdin=subprocess.PIPE)
rng = np.random.default_rng(3); grain = [rng.normal(0, 1.6, (1920, 1080, 1)).astype(np.float32) for _ in range(5)]
thumbs = []
for f in range(N):
    x = frame(f); g = grain[f % 5] * np.clip(x.mean(2, keepdims=True) / 40, 0, 1)      # pure black stays black
    y = np.clip(x + g, 0, 255).astype(np.uint8); p.stdin.write(y.tobytes())
    if f in (2, 11, 19, 25, 35, 41, 55, 61, 70, 90, 102, 116, 123, 135, 160, 177): thumbs.append(Image.fromarray(y).resize((270, 480), Image.LANCZOS))
    if f == 112: Image.fromarray(y).save(OUT / "cover.png")
p.stdin.close(); assert p.wait() == 0
s = Image.new("RGB", (8 * 280, 2 * 490), (90, 90, 90))
for i, t in enumerate(thumbs): s.paste(t, (i % 8 * 280, i // 8 * 490))
s.save(OUT / "sheet.png"); (OUT / "mix.f32").unlink()
