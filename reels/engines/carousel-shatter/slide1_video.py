"""Slide 01 as a 6 s video: intact key art -> impact -> glass breaks, headline stamps in. 1080x1350, 30 fps."""
import json, math, os, subprocess, wave
import numpy as np, cv2
from PIL import Image
import make

FPS, DUR = 30, 6.0
T_HIT = 0.8
OUT = os.path.join(make.HERE, "out")
REVEAL = [0.0, 1.10, 1.40, 1.70, 2.00, 2.70]     # kicker, 4 headline lines, swipe hint

def frame(t):
    if t < T_HIT: prog = 0.0
    else:
        u = (t - T_HIT) / 0.45
        prog = u if u <= 1 else 1 + (t - T_HIT - 0.45) * 0.55
    rev = max([i for i, r in enumerate(REVEAL) if t >= r] + [-1])
    im = make.build(first_only=True, prog=prog, reveal=rev).convert("RGB")
    a = np.asarray(im.crop((0, 0, make.SW, make.SH))).copy()
    # slow push-in before the hit
    if t < T_HIT:
        s = 1 + 0.03 * t / T_HIT
        M = np.float32([[s, 0, (1 - s) * make.SW * 0.68], [0, s, (1 - s) * make.SH * 0.68]])
        a = cv2.warpAffine(a, M, (make.SW, make.SH), borderMode=cv2.BORDER_REFLECT)
    d = t - T_HIT
    if 0 <= d < 0.45:                      # impact: flash + shake + RGB split
        amp = math.exp(-d * 9)
        dx, dy = 22 * amp * math.sin(d * 90), 16 * amp * math.cos(d * 70)
        M = np.float32([[1 + 0.03 * amp, 0, dx - 0.015 * amp * make.SW], [0, 1 + 0.03 * amp, dy - 0.015 * amp * make.SH]])
        a = cv2.warpAffine(a, M, (make.SW, make.SH), borderMode=cv2.BORDER_REFLECT)
        k = int(12 * amp)
        if k: a[:, k:, 0] = a[:, :-k, 0].copy(); a[:, :-k, 2] = a[:, k:, 2].copy()
        if d < 0.12:
            fl = 1 - d / 0.12
            a = np.clip(a.astype(np.float32) + 200 * fl * 0.7, 0, 255).astype(np.uint8)
    # tiny stamp punch on each headline line
    for r in REVEAL[1:5]:
        if 0 <= t - r < 0.12:
            amp = 1 - (t - r) / 0.12
            M = np.float32([[1, 0, 6 * amp], [0, 1, 0]])
            a = cv2.warpAffine(a, M, (make.SW, make.SH), borderMode=cv2.BORDER_REFLECT)
    return a

def render():
    tmp = os.path.join(OUT, "slide01.tmp.mp4"); vid = os.path.join(OUT, "slide01_video.mp4")
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{make.SW}x{make.SH}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "17", "-preset", "veryfast", "-pix_fmt", "yuv420p", tmp],
                         stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)):
        p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); assert p.wait() == 0
    os.replace(tmp, vid)

def audio():
    SR = 48000; N = int(SR * DUR)
    def load(path):
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
        return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()
    man = {}
    for d_ in [os.path.join(make.HERE, "sfx"), os.path.join(make.HERE, "..", "reel", "audio", "sfx2"), os.path.join(make.HERE, "..", "reel", "audio", "sfx")]:
        for a in json.load(open(os.path.join(d_, "audio-manifest.json")))["assets"]:
            man[a["file"]] = (os.path.join(d_, a["file"]), a["analysis"]["energy_peak_seconds"])
    mix = np.zeros((N, 2), np.float32)
    def place(f, t, g, peak=None):
        x = load(man[f][0]); pk = man[f][1] if peak is None else peak
        st = int((t - pk - 1024 / SR) * SR)
        if st < 0: x = x[-st:]; st = 0
        n = min(len(x), N - st); mix[st:st + n] += x[:n] * g
    place("fs-859482.mp3", T_HIT, 0.5)                   # subtle riser into the hit
    place("fs-758207.mp3", T_HIT, 0.9)                   # glass panel shattering
    place("fs-336425.mp3", T_HIT + 0.05, 0.45)           # shards falling
    place("fs-255111.mp3", T_HIT, 0.7)                   # cinematic boom
    place("fs-754422.mp3", T_HIT, 0.4)
    for r in REVEAL[1:5]: place("fs-879272.mp3", r, 0.5)  # low thuds on the headline
    fade = int(0.8 * SR); mix[-fade:] *= np.linspace(1, 0, fade)[:, None]
    mix = mix / max(1e-6, np.abs(mix).max()) * 0.95
    path = os.path.join(OUT, "slide01.wav")
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype("<i2").tobytes())
    final = os.path.join(OUT, "Bekorner_01_video.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(OUT, "slide01_video.mp4"), "-i", path, "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.5:linear=true", "-ar", "48000", "-c:a", "aac", "-b:a", "192k",
                    "-movflags", "+faststart", "-shortest", final], check=True)
    print("wrote", final)

if __name__ == "__main__":
    render(); audio()
