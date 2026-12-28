"""Sound of logo film v2 and the final mp4. python film2_audio.py <dir with part-*.mkv> [mix]    ("mix" = sound only)
120 BPM; the beat is built from the trade: thud = kick, clapperboard = snare, typewriter = hats. All files CC0 (reel/audio manifests)."""
import json, random, subprocess, sys
from functools import lru_cache
from pathlib import Path
import numpy as np
AUD = Path(__file__).resolve().parent.parent / "reel/audio"; O = Path(sys.argv[1]); SR, FPS, N = 48000, 30, 555; L = N * SR // FPS
META = {a["file"][3:-4]: (d, a["analysis"]["energy_peak_seconds"]) for d in ("sfx", "sfx2") for a in json.load(open(AUD / d / "audio-manifest.json"))["assets"]}
@lru_cache(None)
def load(n, rate=1.):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(AUD / META[n][0] / f"fs-{n}.mp3"), "-af", f"asetrate={int(48000 * rate)},aresample=48000", "-f", "f32le", "-ac", "2", "-ar", "48000", "-"] if rate != 1 else
        ["ffmpeg", "-v", "error", "-i", str(AUD / META[n][0] / f"fs-{n}.mp3"), "-f", "f32le", "-ac", "2", "-ar", "48000", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32).reshape(-1, 2).copy(); return x / max(1e-6, np.abs(x).max())
hits, fx = np.zeros((L, 2), np.float32), np.zeros((L, 2), np.float32)
def put(bus, n, f, g, length=None, fade=.06, pan=0., pre=None):
    """The loudest moment of the file lands on frame f; pre = how much of the run-up to keep, seconds."""
    x = load(n); pk = int(META[n][1] * SR); a = max(0, pk - int(pre * SR)) if pre is not None else 0; b = min(len(x), pk + int(length * SR)) if length else len(x)
    x = x[a:b].copy(); m = min(len(x), int(fade * SR)); x[-m:] *= np.linspace(1, 0, m)[:, None]
    if a: q = min(len(x), int(.02 * SR if pre < .1 else pre * .6 * SR)); x[:q] *= np.linspace(0, 1, q)[:, None]
    s = int(f * SR / FPS) - (pk - a)
    if s < 0: x = x[-s:]; s = 0
    x = x[:max(0, L - s)]; bus[s:s + len(x)] += x * g * np.array([1 - max(0, pan), 1 + min(0, pan)], np.float32)
kick = lambda f, g=.55: (put(hits, "879272", f, g), put(hits, "96137", f, g * .4))
snap = lambda f, g=.3: put(hits, "484323", f, g, .16, pre=.01)
tick = lambda f, g=.16, p=0.: put(fx, "360602", f, g, .07, .03, p, .01)
boom = lambda f, g=.5, n="408141", l=.7: put(hits, n, f, g, l, .4, pre=.03)
woosh = lambda f, g=.3, n="449996": put(fx, n, f, g, .22, .15)
rnd = random.Random(4)
# 1 the red closes to a triangle; lines snap
boom(0, .6, "671306", .8); woosh(13, .35, "427823"); [tick(16 + i * 3, .2, (-1) ** i * .5) for i in range(4)]; put(fx, "859482", 30, .22, .02, .02, pre=.7)
# the beat: kick on every beat, clap on every second, typewriter on the eighths
for b in range(2, 30):
    f = b * 15
    if f in (240, 435): continue
    kick(f, .6 if b % 2 == 0 else .48)
    if b % 2 and not 240 <= f < 300: snap(f, .22)
    if f >= 105 and not 240 <= f < 270: tick(f + 7.5, .17, .4); (b % 2 == 0) and tick(f + 11.25, .1, -.4)
# 2-3 drawing, typing: keys at an uneven human pace, a paper slide into the storm
[tick(32 + i * 2.1, .09 + .05 * rnd.random(), rnd.uniform(-.6, .6)) for i in range(8)]
f = 60
while f < 74: tick(f, .28 + .12 * rnd.random(), rnd.uniform(-.3, .3)); f += rnd.choice((1.25, 1.5, 1.9, 2.3))
put(fx, "464302", 76, .5, .35, .2); woosh(84, .45, "812645"); woosh(96, .28, "425706"); boom(75, .35)
boom(105, .4, "671306", .4); [tick(120 + i * 1.6, .24, -.6 + i * .11) for i in range(12)]; woosh(148, .4, "427823")
for i in range(6): boom(150 + i * 15, (.5, .34, .42, .34, .42, .34)[i], ("671306", "408141")[i % 2], .35)
put(fx, "788643", 180, .4, .15)
# 8 the slate: everything holds its breath, then the clap
put(fx, "859482", 254, .3, .01, .02, pre=.45); put(hits, "484323", 255, 1.0); boom(255, .45, "671306", .6)
[tick(f, .3) for f in (270, 280, 290)]; [boom(f, .3, "408141", .25) for f in (270, 280, 290)]
put(fx, "348225", 300, .8); boom(300, .6, "754422", .8)
[put(fx, "458065", f, .3, .12) for f in (330, 339, 345, 354)]; [put(fx, "676375", f, .22, .1, pre=.02) for f in (360, 370, 380)]; [tick(360 + i * 1.5, .12, rnd.uniform(-.7, .7)) for i in range(18)]
boom(390, .4, "671306", .45); woosh(393, .35, "812680"); put(fx, "788643", 420, .7, .15)
r = 428
while r < 446: put(fx, "348225", r, .16 + .1 * rnd.random(), .1, pan=rnd.uniform(-.8, .8)); r += rnd.choice((1, 1.5, 2))
[(put(fx, "676375", 450 + i * 3, .4, .08, pre=.01), kick(450 + i * 3, .3)) for i in range(5)]
# 16 the triangle hops along the letters: dry small taps rising, then the landing is the biggest hit of the film
[(put(hits, "332670", f, .3 + i * .06, .15), tick(f, .3)) for i, f in enumerate((471, 477, 483, 489))]
put(fx, "859482", 494, .35, .01, .02, pre=.5); kick(495, .8); boom(495, .75, "754422", 1.5); boom(495, .4, "671306", .8); [tick(500 + i * 1.1, .15) for i in range(12)]
put(fx, "148930", 553, .22, .02, .02, pre=.5); woosh(552, .3, "427823")
bed = load("856174")[int(.9 * SR):int(2.4 * SR)]; bed = bed / np.abs(bed).max(); xf = int(.3 * SR); q = np.linspace(0, 1, xf)[:, None]; loop = bed[:-xf].copy(); loop[:xf] = bed[:xf] * q + bed[-xf:] * (1 - q)
bed = np.tile(loop, (L // len(loop) + 1, 1))[:L] * .06; g = np.ones(L, np.float32)
for f in (240, 255, 300, 420, 495): b = f * SR // FPS; n = 3 * SR // FPS; g[b - n:b - 240] *= np.linspace(.5, .12, n - 240)      # a short hole before the big ones
mix = (hits + fx) * g[:, None] + bed * np.minimum(1, g * 1.0)[:, None]; mix[-int(.03 * SR):] *= np.linspace(1, .2, int(.03 * SR))[:, None]
RAW = ["-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", str(O / "mix2.f32")]
for _ in range(4):
    (O / "mix2.f32").write_bytes(mix.astype("<f4").tobytes()); log = subprocess.run(["ffmpeg", "-hide_banner", *RAW, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    lufs = float(log.rsplit("I:", 1)[1].split("LUFS")[0]); mix = np.tanh(mix * 10 ** ((-14.3 - lufs) / 20) / .78) * .78
(O / "mix2.f32").write_bytes(mix.astype("<f4").tobytes()); e = np.array([np.sqrt((mix[i * 1600:(i + 1) * 1600] ** 2).mean()) for i in range(N)]); db = 20 * np.log10(e + 1e-9)
print("LUFS", lufs, "peak dB %.1f" % (20 * np.log10(np.abs(mix).max()))); print("by beat", [round(float(db[i:i + 15].max())) for i in range(0, N, 15)]); print("quietest 5-frame stretch %.1f dB" % min(db[i:i + 5].max() for i in range(N - 5)))
if len(sys.argv) < 3:
    parts = sorted(O.glob("part-*.mkv")); (O / "list.txt").write_text("".join(f"file '{p}'\n" for p in parts))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(O / "list.txt"), *RAW, "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
        "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-maxrate", "20M", "-bufsize", "30M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "-t", "18.5", "-movflags", "+faststart", str(O / "maghakian-logo-18s.mp4")], check=True)
