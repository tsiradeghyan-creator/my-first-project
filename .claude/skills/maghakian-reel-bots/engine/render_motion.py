#!/usr/bin/env python3
"""Render a motion-graphics reel: episode.json (+ timeline.json from align.py) -> 1080x1920 MP4.

  python3 render_motion.py episode.json out --preview 1.2 6.8 13.5   # look at frames first
  python3 render_motion.py episode.json out                          # full render

The page (motion.html) draws every frame from the time alone (window.seek), so frames are exact.
Frames are taken as JPEG from the canvas and piped to ffmpeg. Voice is the beat files laid on the
timeline; SFX (CC0, from the repo's reels/engines/reel/audio) are mixed low under the voice.
"""
import argparse, base64, json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
W, H = 1080, 1920
FPS = 30


def b64(path):
    return base64.b64encode(open(path, "rb").read()).decode()


def build_page(ep, tl, out_dir):
    fonts = os.path.join(ROOT, "assets", "fonts")
    css = ""
    for weight, f in [(600, "Montserratarm-SemiBold.otf"), (700, "Montserratarm-Bold.otf"), (800, "Montserratarm-ExtraBold.otf")]:
        css += f"@font-face{{font-family:'MArm';font-weight:{weight};src:url(data:font/otf;base64,{b64(os.path.join(fonts, f))}) format('opentype');}}\n"
    for weight, style, f in [(400, "normal", "GHEAMariamReg.otf"), (700, "normal", "GHEAMariamBld.otf"), (400, "italic", "GHEAMariamRIt.otf")]:
        css += f"@font-face{{font-family:'Mariam';font-weight:{weight};font-style:{style};src:url(data:font/otf;base64,{b64(os.path.join(fonts, f))}) format('opentype');}}\n"
    css += f"@font-face{{font-family:'MonoX';font-weight:400;src:url(data:font/ttf;base64,{b64(os.path.join(fonts, 'FreeMono.ttf'))}) format('truetype');}}\n"
    css += f"@font-face{{font-family:'MonoX';font-weight:600;src:url(data:font/ttf;base64,{b64(os.path.join(fonts, 'FreeMono.ttf'))}) format('truetype');}}\n"
    logo = "data:image/svg+xml;base64," + b64(os.path.join(ROOT, "assets", "logo", ep.get("logo", "maghakian-logo-reversed.svg")))
    css += f"@font-face{{font-family:'MArm';font-weight:500;src:url(data:font/otf;base64,{b64(os.path.join(fonts, 'Montserratarm-Medium.otf'))}) format('opentype');}}\n"
    html = open(os.path.join(HERE, ep.get("template", "motion.html")), encoding="utf-8").read()
    if "/*CORE*/" in html:
        html = html.replace("/*CORE*/", open(os.path.join(HERE, "core.js"), encoding="utf-8").read())
    html = html.replace("/*FONTS*/", css)
    html = html.replace("/*EPISODE*/null", json.dumps(ep, ensure_ascii=False))
    html = html.replace("/*TIMELINE*/null", json.dumps(tl, ensure_ascii=False))
    html = html.replace('/*LOGO*/""', json.dumps(logo))
    path = os.path.join(out_dir, "page.html")
    open(path, "w", encoding="utf-8").write(html)
    return path


def open_page(page_path):
    from playwright.sync_api import sync_playwright
    pw = sync_playwright().start()
    br = pw.chromium.launch(executable_path=os.environ.get("CHROME", "/usr/bin/google-chrome"),
                            args=["--no-sandbox", "--disable-gpu", "--force-color-profile=srgb"])
    pg = br.new_page(viewport={"width": 540, "height": 960})
    errors = []
    pg.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    pg.on("pageerror", lambda e: errors.append(str(e)))
    pg.goto("file://" + page_path + "?render")
    pg.wait_for_function("window.READY !== undefined")
    pg.evaluate("window.READY")
    if errors:
        sys.exit("page errors: " + " | ".join(errors))
    return pw, br, pg


GRAB = "t => { window.seek(t); return document.getElementById('c').toDataURL('image/jpeg', 0.92); }"


def mix_audio(ep, tl, out_dir, base):
    total = tl["total"]
    inputs, filters, labels = [], [], []
    for i, b in enumerate(tl["beats"]):
        inputs += ["-i", b["audio"] if os.path.isabs(b["audio"]) else os.path.join(base, b["audio"])]
        d = int(b["start"] * 1000)
        filters.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={d}|{d}[v{i}]")
        labels.append(f"[v{i}]")
    n = len(inputs) // 2
    voice = "".join(labels) + f"amix=inputs={len(labels)}:normalize=0[voice]"
    filters.append(voice)
    sfx_dir = os.path.join(base, ep["sfx_dir"]) if ep.get("sfx_dir") and not os.path.isabs(ep["sfx_dir"]) else ep.get("sfx_dir") or os.path.join(ROOT, "..", "..", "..", "reels", "engines", "reel", "audio")
    sfx = []
    tlf = {"beats": tl["beats"], "end": tl["end_card_start"]}
    for j, s in enumerate(ep.get("sfx", [])):
        f = os.path.join(sfx_dir, s["file"])
        if not os.path.exists(f):
            print("missing sfx", f); continue
        at = resolve(s["at"], tlf)
        inputs += ["-i", f]
        k = n + len(sfx)
        d = max(0, int((at + s.get("offset", 0)) * 1000))
        vol = s.get("db", -16)
        filters.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo,volume={vol}dB,adelay={d}|{d}[s{len(sfx)}]")
        sfx.append(f"[s{len(sfx)}]")
    if sfx:
        filters.append("[voice]" + "".join(sfx) + f"amix=inputs={len(sfx) + 1}:normalize=0[mix]")
        out_label = "[mix]"
    else:
        out_label = "[voice]"
    filters.append(f"{out_label}loudnorm=I=-12.5:TP=-2:LRA=11,aresample=48000,alimiter=limit=0.79:level=false,apad=whole_dur={total}[out]")
    wav = os.path.join(out_dir, "mix.wav")
    subprocess.run(["ffmpeg", "-y", "-v", "error", *inputs, "-filter_complex", ";".join(filters),
                    "-map", "[out]", "-t", str(total), wav], check=True)
    return wav


def resolve(ref, tlf):
    if isinstance(ref, (int, float)):
        return float(ref)
    if isinstance(ref, str):
        if ref == "end":
            return tlf["end"]
        b = int(ref[1:].rstrip("e"))
        return tlf["beats"][b - 1]["start"]
    b, w = ref[0], ref[1]
    words = tlf["beats"][b - 1]["words"]
    wd = words[min(w, len(words)) - 1]
    return wd["e"] if len(ref) > 2 and ref[2] == "e" else wd["s"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("episode"); ap.add_argument("out")
    ap.add_argument("--preview", nargs="*", type=float)
    a = ap.parse_args()
    ep_path = os.path.abspath(a.episode)
    base = os.path.dirname(ep_path)
    ep = json.load(open(ep_path))
    global FPS
    FPS = ep.get("fps", 30)
    tl = json.load(open(os.path.join(base, "timeline.json")))
    os.makedirs(a.out, exist_ok=True)
    page = build_page(ep, tl, os.path.abspath(a.out))
    pw, br, pg = open_page(page)
    try:
        if a.preview is not None:
            for t in a.preview:
                data = pg.evaluate(GRAB, t)
                open(os.path.join(a.out, f"prev_{t:05.2f}.jpg"), "wb").write(base64.b64decode(data.split(",")[1]))
            print("previews in", a.out)
            return
        total = tl["total"]
        silent = os.path.join(a.out, "video.part.mp4")
        ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg",
                               "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", silent],
                              stdin=subprocess.PIPE)
        nf = int(total * FPS)
        for f in range(nf):
            data = pg.evaluate(GRAB, f / FPS)
            ff.stdin.write(base64.b64decode(data.split(",")[1]))
            if f % 150 == 0:
                print(f"frame {f}/{nf}", flush=True)
        ff.stdin.close(); ff.wait()
        if ff.returncode:
            sys.exit("encode failed")
    finally:
        br.close(); pw.stop()
    if ep.get("muted"):
        final = os.path.join(a.out, ep["slug"] + ".mp4")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", silent, "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-profile:v", "high", "-pix_fmt", "yuv420p", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-an", "-movflags", "+faststart", final], check=True)
        os.remove(silent); print(json.dumps({"reel": final, "seconds": tl["total"]})); return
    wav = mix_audio(ep, tl, a.out, base)
    final = os.path.join(a.out, ep["slug"] + ".mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", silent, "-i", wav, "-map", "0:v", "-map", "1:a",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "21", "-maxrate", "9M", "-bufsize", "18M", "-profile:v", "high", "-pix_fmt", "yuv420p",
                    "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
                    "-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                    "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", final + ".part.mp4"], check=True)
    os.replace(final + ".part.mp4", final)
    os.remove(silent)
    print(json.dumps({"reel": final, "seconds": tl["total"]}))


if __name__ == "__main__":
    main()
