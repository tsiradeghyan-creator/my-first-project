"""Reel 2 v2 audio: "Epic Symphonic Dubstep" (SoundFlakes, CC BY 4.0, freesound 523339) edited on its own
beat grid + Freesound CC0 cinematic SFX. No synth blips, no bright chimes."""
import json, os, subprocess, numpy as np, wave
HERE = os.path.dirname(os.path.abspath(__file__))
SR = 48000
ev = json.load(open(os.path.join(HERE, "out", "events.json")))
DUR = ev["duration"]; BEAT = ev["beat"]
TAIL = 1.2
N = int(SR * (DUR + 0.05))

def load(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()

# ---- music edit: song beats 21-75 (build -> full section), then 159-181 (final climax + natural ending)
song = load(os.path.join(HERE, "music_cand", "fs-523339.mp3"))
SB = 60 / 93.612
T0 = -0.039
sb = lambda k: T0 + k * SB
segs = [(sb(21), sb(75)), (sb(159), sb(181) + 2.0)]
music = np.zeros((N, 2), np.float32); pos = 0; xf = int(0.025 * SR)
for a, b in segs:
    s0, s1 = int(a * SR), min(len(song), int(b * SR))
    chunk = song[max(0, s0 - xf):s1 + xf].copy()
    ramp = np.linspace(0, 1, 2 * xf)[:, None]
    chunk[:2 * xf] *= ramp; chunk[-2 * xf:] *= ramp[::-1]
    st = pos - xf
    lo = max(0, st); hi = min(N, st + len(chunk))
    if hi > lo: music[lo:hi] += chunk[lo - st:hi - st]
    pos += s1 - s0
print("music edit length", pos / SR, "video", DUR)
fade_n = int(0.6 * SR); music[N - fade_n:] *= np.linspace(1, 0, fade_n)[:, None] ** 2

# ---- sfx ----
DIRS = [os.path.join(HERE, "audio", "sfx2"), os.path.join(HERE, "audio", "sfx")]
man = {}
for d in DIRS:
    for a in json.load(open(os.path.join(d, "audio-manifest.json")))["assets"]:
        man[a["file"]] = (os.path.join(d, a["file"]), a["analysis"]["energy_peak_seconds"])
cache = {}
def S(f):
    if f not in cache: cache[f] = load(man[f][0])
    return cache[f]
sfx = np.zeros((N, 2), np.float32)
OUT_OFF = 1024 / SR
def place(f, t_peak, gain, pan=0.0, peak=None):
    x = S(f); pk = man[f][1] if peak is None else peak
    st = int((t_peak - pk - OUT_OFF) * SR)
    if st < 0: x = x[-st:]; st = 0
    n = min(len(x), N - st)
    if n <= 0: return
    g = np.array([np.sqrt(1 - pan), np.sqrt(1 + pan)], np.float32) * gain
    sfx[st:st + n] += x[:n] * g

cnt = {}
for i, (t, kind) in enumerate(ev["events"]):
    c = cnt[kind] = cnt.get(kind, 0) + 1; pan = ((i * 37) % 9 - 4) / 16
    if kind == "hit":        # light accent: low thud
        place("fs-879272.mp3" if c % 2 else "fs-96137.mp3", t, 0.55, pan)
    elif kind == "impact":   # big words
        place("fs-408141.mp3", t, 0.55)
    elif kind == "boom":     # the few camera slams
        place("fs-255111.mp3", t, 0.7); place("fs-754422.mp3", t, 0.45)
    elif kind == "braam":    # music jump into the proof section
        place("fs-592041.mp3", t, 0.55, peak=0.05)
    elif kind == "end":      # logo
        place("fs-671306.mp3", t, 0.8); place("fs-148930.mp3", t, 0.35)
    elif kind == "type":
        place("fs-360602.mp3", t, 0.22, pan)
    elif kind == "swoosh":
        place("fs-812645.mp3", t, 0.35, pan)
    elif kind == "paper":
        place("fs-464302.mp3", t, 0.45, pan)

TR = {"whip": [("fs-812645.mp3", 0.4), ("fs-812680.mp3", 0.4)], "flash": [("fs-812680.mp3", 0.35)],
      "iris": [("fs-648614.mp3", 0.35)], "paper": [("fs-464302.mp3", 0.7)],
      "zoom": [("fs-427823.mp3", 0.45)], "leak": [("fs-859482.mp3", 0.3)], "glitch": [("fs-458065.mp3", 0.45)],
      "stripes": [("fs-425706.mp3", 0.4)], "wipe": [("fs-427823.mp3", 0.4)], "cut": []}
wc = 0
for sm in ev["seams"]:
    opts = TR[sm["type"]]
    if sm["type"] == "whip":
        f, g = opts[wc % 2]; wc += 1; place(f, sm["t"], g)
    else:
        for f, g in opts: place(f, sm["t"], g)
# riser + slam into the title card
place("fs-770200.mp3", ev["starts"][1], 0.45)

mix = music * 0.72 + sfx
peak = np.abs(mix).max(); print("peak before", peak)
mix = mix / max(peak, 1e-6) * 0.95
out = os.path.join(HERE, "out", "mix.wav")
with wave.open(out, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(mix, -1, 1) * 32767).astype("<i2").tobytes())
print("wrote", out)
