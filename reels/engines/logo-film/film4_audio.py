"""Sound of logo film v4 and the final mp4. python film4_audio.py <dir with part-*.mkv> [mix]    ("mix" = sound only)
120 BPM; the beat is built from the trade: thud = kick, clapperboard = snare, typewriter = hats. All files CC0 (reel/audio manifests)."""
import json, math, random, subprocess, sys
from functools import lru_cache
from pathlib import Path
import numpy as np
AUD = Path(__file__).resolve().parent.parent / "reel/audio"; O = Path(sys.argv[1]); SR, FPS, N = 48000, 30, 1005; L = N * SR // FPS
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
# 1-4 as in v2: the red closes, the logo is drafted, a line is typed, the pages fly
boom(0, .6, "671306", .8); woosh(13, .35, "427823"); [tick(16 + i * 3, .2, (-1) ** i * .5) for i in range(4)]; put(fx, "859482", 30, .22, .02, .02, pre=.7)
QUIET = {4, 29, 43, 59}                                  # beats left empty: the night, the slate, the book, the last hop
for b in range(2, 59):
    f = b * 15
    if b in QUIET: continue
    kick(f, .6 if b % 2 == 0 else .46)
    if b % 2 and not 60 <= f < 105 and not 420 <= f < 465: snap(f, .22)
    if 105 <= f < 420 or f >= 465: tick(f + 7.5, .16, .4); (b % 2 == 0) and tick(f + 11.25, .1, -.4)
[tick(32 + i * 2.1, .09 + .05 * rnd.random(), rnd.uniform(-.6, .6)) for i in range(8)]
# 3 the night of 2016: the lamp flickers on, slow keys; 4 the line is typed, 5 the pages fly
boom(60, .5, "754422", .8); put(fx, "458065", 63, .3, .12); put(fx, "676375", 66.5, .34, .12, pre=.02); [tick(f, .22 + .05 * rnd.random(), rnd.uniform(-.2, .2)) for f in (70, 73, 77, 79, 83, 86)]; f = 90
while f < 104: tick(f, .28 + .12 * rnd.random(), rnd.uniform(-.3, .3)); f += rnd.choice((1.25, 1.5, 1.9, 2.3))
put(fx, "464302", 106, .5, .35, .2); woosh(114, .45, "812645"); woosh(126, .28, "425706"); boom(105, .35)
# 6 the puppets: wooden knocks as the legs swing
boom(135, .4, "671306", .4); [put(hits, "332670", 135 + i * 5.6, .26 + .06 * (i % 2), .10, pan=(-1) ** i * .4) for i in range(8)]; woosh(137, .3, "812680")
# 7 dominoes: thirty clicks from left to right, then the last one lands
[put(hits, "332670", 181 + i * 1.18, .16 + i * .006, .07, pan=math.sin(i * .22) * .6) for i in range(30)]; boom(218, .5, "408141", .4)
# 8 paper theatre: every set slides in with paper, the genre hits on the downbeat
for i in range(6): boom(225 + i * 30, .42, ("671306", "408141")[i % 2], .5); put(fx, "464302", 227 + i * 30, .42, .3, .2)
woosh(238, .3, "425706"); put(fx, "348225", 346, .6); [put(hits, "332670", 285 + i * 7.5, .22, .12) for i in range(4)]
# 9 two hands: the pencil scratches, the small slate shuts; 10 the big slate answers
woosh(408, .4, "449996"); woosh(412, .35, "427823"); [tick(414 + i * 2, .16, -.5) for i in range(5)]; put(hits, "484323", 426, .5, .2, pre=.01)
put(fx, "859482", 449, .3, .01, .02, pre=.45); put(hits, "484323", 450, 1.0); boom(450, .45, "671306", .5)
# 11 accordion: one low hit and one whoosh per stage; 12 the package, 13 two ways to work
for i in range(4): boom(465 + i * 15, .4 + i * .05, "408141", .3); woosh(467 + i * 15, .32, ("427823", "449996")[i % 2])
woosh(526, .3, "812680"); boom(540, .6, "754422", .8); boom(570, .4, "671306", .4); woosh(574, .35, "427823"); woosh(585, .35, "449996"); put(fx, "676375", 586, .3, .12, pre=.02)
# 14 AI: a grain of ticks gathers, digital glitches
[tick(615 + 24 * rnd.random(), .05 + .1 * rnd.random(), rnd.uniform(-.9, .9)) for _ in range(46)]; put(fx, "458065", 615, .35, .14); put(fx, "458065", 630, .28, .12); boom(630, .4, "671306", .5); [tick(639 + i * 1.5, .13, rnd.uniform(-.3, .3)) for i in range(12)]
# 15 the book opens, the story stands up
put(fx, "464302", 666, .7, .4, .25); woosh(670, .4, "812645"); boom(675, .4, "408141", .4); [put(hits, "332670", 685 + i * 3, .26, .1) for i in range(5)]
# 16 one zoom through five screens: a whoosh into each
for i in range(5): woosh(720 + i * 15 + 10, .42, ("812645", "427823", "449996", "812680", "812645")[i]); boom(720 + i * 15, .36 + .04 * i, ("671306", "408141")[i % 2], .35)
# 17 numbers, 18 the pile: sheets land faster and faster, a deep stop at the top
[boom(f, .42, "671306", .3) for f in (795, 810)]; [tick(795 + i * 1.5, .12, rnd.uniform(-.7, .7)) for i in range(20)]
[put(hits, "332670", 826 + 32 * (i / 26) ** .8, .10 + .008 * i, .06, pan=rnd.uniform(-.3, .3)) for i in range(26)]; put(fx, "464302", 830, .4, .4, .2); boom(859, .6, "754422", .5)
# 19 windows, 20 the triangle hops home
put(fx, "788643", 870, .7, .15); r = 878
while r < 897: put(fx, "348225", r, .16 + .1 * rnd.random(), .1, pan=rnd.uniform(-.8, .8)); r += rnd.choice((1, 1.5, 2))
[(put(hits, "332670", f, .3 + i * .06, .15), tick(f, .3)) for i, f in enumerate((906, 912, 918, 924))]
put(fx, "859482", 929, .35, .01, .02, pre=.5); kick(930, .8); boom(930, .75, "754422", 1.5); boom(930, .4, "671306", .8); [tick(935 + i * 1.6, .14) for i in range(8)]
for f in (945, 960, 975): kick(f, .28); tick(f + 7.5, .12, .4)
put(fx, "148930", 1003, .22, .02, .02, pre=.5); woosh(1002, .3, "427823")
bed = load("856174")[int(.9 * SR):int(2.4 * SR)]; bed = bed / np.abs(bed).max(); xf = int(.3 * SR); q = np.linspace(0, 1, xf)[:, None]; loop = bed[:-xf].copy(); loop[:xf] = bed[:xf] * q + bed[-xf:] * (1 - q)
bed = np.tile(loop, (L // len(loop) + 1, 1))[:L] * .06; g = np.ones(L, np.float32)
for f in (60, 435, 450, 540, 615, 930): b = f * SR // FPS; n = 3 * SR // FPS; g[b - n:b - 240] *= np.linspace(.5, .12, n - 240)      # a short hole before the big ones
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
        "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-maxrate", "20M", "-bufsize", "30M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "-t", "33.5", "-movflags", "+faststart", str(O / "maghakian-logo-33s.mp4")], check=True)
