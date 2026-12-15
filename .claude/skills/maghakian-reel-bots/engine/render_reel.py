#!/usr/bin/env python3
"""Maghakian reel engine: episode.json + one voice file per beat -> 1080x1920 Reel.

Brand: black / white / graphite, ONE red accent (#D90429), Montserrat Armenian,
real logo SVG. Faceless kinetic typography, hard cuts, voice only (no music unless
a proper music file is supplied in episode.json -> "music").

Usage:
  python3 render_reel.py episode.json out_dir
"""
import json, math, os, subprocess, sys, shutil, textwrap

import cairo
import cairosvg

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FONT_DIR = os.path.join(ROOT, "assets", "fonts")
LOGO_REV = os.path.join(ROOT, "assets", "logo", "maghakian-logo-reversed.svg")

W, H, FPS = 1080, 1920, 30
BLACK, WHITE, GRAPHITE = (0, 0, 0), (1, 1, 1), (0x11 / 255,) * 3
GREY = (0.55, 0.55, 0.55)
RED = (0xD9 / 255, 0x04 / 255, 0x29 / 255)
SAFE_TOP, SAFE_BOTTOM, SAFE_RIGHT = 360, 1420, 120
MARGIN_X = 90
SANS = "Montserrat arm"
MONO = "FreeMono"
PAD_AFTER_BEAT = 0.22  # breath between beats (s)
END_CARD = 2.2         # seconds


# ---------------------------------------------------------------- setup
def install_fonts():
    dst = os.path.expanduser("~/.fonts")
    os.makedirs(dst, exist_ok=True)
    changed = False
    for f in os.listdir(FONT_DIR):
        if f.lower().endswith((".otf", ".ttf")) and not os.path.exists(os.path.join(dst, f)):
            shutil.copy(os.path.join(FONT_DIR, f), dst)
            changed = True
    if changed:
        subprocess.run(["fc-cache", "-f"], check=False, stdout=subprocess.DEVNULL)


def probe_duration(path):
    out = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                   "-of", "csv=p=0", path]).decode().strip()
    return float(out)


def ease_out(t):
    t = max(0.0, min(1.0, t))
    return 1 - (1 - t) ** 3


def ease_in_out(t):
    t = max(0.0, min(1.0, t))
    return 3 * t * t - 2 * t * t * t


# ---------------------------------------------------------------- text helpers
def font(cr, size, weight="bold", family=SANS):
    w = cairo.FONT_WEIGHT_BOLD if weight == "bold" else cairo.FONT_WEIGHT_NORMAL
    cr.select_font_face(family, cairo.FONT_SLANT_NORMAL, w)
    cr.set_font_size(size)


def text_w(cr, s):
    return cr.text_extents(s).x_advance


def wrap(cr, text, max_w):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        trial = (cur + " " + w_).strip()
        if text_w(cr, trial) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def draw_text(cr, s, x, y, rgb, alpha=1.0):
    cr.set_source_rgba(*rgb, alpha)
    cr.move_to(x, y)
    cr.show_text(s)


def triangle(cr, cx, cy, size, rgb=RED, alpha=1.0, angle=-35):
    """Red triangle mark, same rotation as the dot of the 'i' in the logo."""
    cr.save()
    cr.translate(cx, cy)
    cr.rotate(math.radians(angle))
    h = size * math.sqrt(3) / 2
    cr.move_to(0, -2 * h / 3)
    cr.line_to(size / 2, h / 3)
    cr.line_to(-size / 2, h / 3)
    cr.close_path()
    cr.set_source_rgba(*rgb, alpha)
    cr.fill()
    cr.restore()


def headline(cr, text, t, y_top, size=92, color=WHITE, accent_word=None, max_w=None, stagger=0.07):
    """Word-by-word reveal. Returns bottom y."""
    max_w = max_w or (W - 2 * MARGIN_X - SAFE_RIGHT + 40)
    font(cr, size)
    lines = wrap(cr, text, max_w)
    lh = size * 1.18
    i = 0
    for li, line in enumerate(lines):
        x = MARGIN_X
        y = y_top + size + li * lh
        for word in line.split():
            p = ease_out((t - i * stagger) / 0.35)
            if p > 0:
                rgb = RED if accent_word and word.strip(".,։՝«»?") == accent_word else color
                draw_text(cr, word, x, y + (1 - p) * 26, rgb, p)
            x += text_w(cr, word + " ")
            i += 1
    return y_top + size + (len(lines) - 1) * lh + size * 0.35


# ---------------------------------------------------------------- captions
def caption_chunks(text, max_words=4):
    words = text.split()
    chunks, cur = [], []
    for w_ in words:
        cur.append(w_)
        if len(cur) >= max_words or w_.endswith(("։", ".", ",", "՝", "?", "՞", "!")):
            chunks.append(" ".join(cur))
            cur = []
    if cur:
        chunks.append(" ".join(cur))
    total = sum(len(c) for c in chunks) or 1
    return chunks, [len(c) / total for c in chunks]


def draw_caption(cr, text, local_t, dur):
    chunks, shares = caption_chunks(text)
    acc, idx = 0.0, len(chunks) - 1
    for i, s in enumerate(shares):
        if local_t < (acc + s) * dur:
            idx = i
            break
        acc += s
    chunk = chunks[idx]
    font(cr, 54, "bold")
    lines = wrap(cr, chunk, W - 2 * MARGIN_X - SAFE_RIGHT)
    y0 = 1290 - (len(lines) - 1) * 66
    for li, ln in enumerate(lines):
        tw = text_w(cr, ln)
        x = (W - SAFE_RIGHT + 40 - tw) / 2
        # soft plate so captions survive any visual
        cr.set_source_rgba(0, 0, 0, 0.55)
        cr.rectangle(x - 22, y0 + li * 66 - 52, tw + 44, 70)
        cr.fill()
        draw_text(cr, ln, x, y0 + li * 66, WHITE)


# ---------------------------------------------------------------- beat visuals
def v_title(cr, b, t, dur):
    triangle(cr, MARGIN_X + 16, SAFE_TOP + 70, 30, alpha=ease_out(t / 0.3))
    headline(cr, b["on_screen"]["text"], t, SAFE_TOP + 120, size=b["on_screen"].get("size", 96),
             accent_word=b["on_screen"].get("accent"))


def script_page(cr, x, y, w, h, t, lines, typed=1.0):
    cr.set_source_rgb(*WHITE)
    cr.rectangle(x, y, w, h)
    cr.fill()
    font(cr, 25, "normal", MONO)
    cr.set_source_rgb(*GRAPHITE)
    total = sum(len(l) for l in lines) or 1
    budget = int(total * typed)
    ly = y + 70
    for kind, l in lines:
        if budget <= 0:
            break
        s = l[:budget]
        budget -= len(l)
        lx = {"scene": x + 60, "action": x + 60, "char": x + w * 0.42, "dia": x + w * 0.25}[kind]
        draw_text(cr, s, lx, ly, GRAPHITE)
        ly += 34 if kind != "scene" else 46


PAGE_LINES = [
    ("scene", "ՆԵՐՍ. ՍՏՈՒԴԻԱ - ԳԻՇԵՐ"),
    ("action", "Սեղանին՝ սառած սուրճ։ Էկրանին՝"),
    ("action", "դատարկ էջ։ Կուրսորը թարթում է։"),
    ("char", "ԱՆԻ"),
    ("dia", "Էս տեսարանը մի էջից"),
    ("dia", "երկար չի լինելու։"),
    ("action", "Նա ջնջում է ամբողջ պարբերությունը։"),
    ("char", "ՏԻԳՐԱՆ"),
    ("dia", "Իսկ բյուջե՞ն։"),
]


def v_page(cr, b, t, dur):
    os_ = b["on_screen"]
    p = ease_out(t / 0.5)
    pw, ph = 640, 830
    px = (W - SAFE_RIGHT + 40 - pw) / 2
    py = 470 + (1 - p) * 120
    cr.save()
    cr.translate(px + pw / 2, py + ph / 2)
    cr.rotate(math.radians(-2.5 * (1 - p)))
    cr.translate(-(px + pw / 2), -(py + ph / 2))
    script_page(cr, px, py, pw, ph, t, os_.get("lines") and [tuple(l) for l in os_["lines"]] or PAGE_LINES,
                typed=min(1.0, t / max(0.8, dur * 0.7)))
    cr.restore()
    # timer badge
    if os_.get("timer"):
        cx, cy, r = px + pw - 10, py + 20, 92
        cr.set_source_rgb(*BLACK)
        cr.arc(cx, cy, r + 10, 0, 2 * math.pi)
        cr.fill()
        cr.set_line_width(10)
        cr.set_source_rgba(*GREY, 0.5)
        cr.arc(cx, cy, r - 6, 0, 2 * math.pi)
        cr.stroke()
        frac = min(1.0, t / max(dur * 0.85, 0.1))
        cr.set_source_rgb(*RED)
        cr.arc(cx, cy, r - 6, -math.pi / 2, -math.pi / 2 + 2 * math.pi * frac)
        cr.stroke()
        font(cr, 44, "bold")
        s = os_["timer"]
        draw_text(cr, s, cx - text_w(cr, s) / 2, cy + 16, WHITE)
    if os_.get("label"):
        font(cr, 64, "bold")
        draw_text(cr, os_["label"], MARGIN_X, SAFE_TOP + 70, WHITE, ease_out((t - 0.3) / 0.4))


def v_type(cr, b, t, dur):
    os_ = b["on_screen"]
    # margin guides
    a = ease_out(t / 0.4)
    cr.set_line_width(2)
    cr.set_source_rgba(*GREY, 0.6 * a)
    for x in (MARGIN_X + 40, W - SAFE_RIGHT - 60):
        cr.move_to(x, SAFE_TOP + 260)
        cr.line_to(x, 1160)
        cr.stroke()
    big = os_["text"]
    n = int(len(big) * min(1.0, t / max(0.9, dur * 0.45)))
    font(cr, os_.get("size", 120), "normal", MONO)
    s = big[:n]
    x = MARGIN_X + 60
    draw_text(cr, s, x, 860, WHITE)
    if int(t * 2) % 2 == 0 or n < len(big):
        cr.set_source_rgb(*RED)
        cr.rectangle(x + text_w(cr, s) + 6, 760, 14, 120)
        cr.fill()
    if os_.get("sub"):
        font(cr, 52, "bold")
        for i, ln in enumerate(wrap(cr, os_["sub"], W - 2 * MARGIN_X - SAFE_RIGHT)):
            draw_text(cr, ln, MARGIN_X + 60, 1000 + i * 66, WHITE, ease_out((t - 0.8) / 0.4))


def v_compare(cr, b, t, dur):
    os_ = b["on_screen"]
    colw = (W - SAFE_RIGHT - 2 * MARGIN_X + 40) / 2
    for i, item in enumerate(os_["items"]):
        p = ease_out((t - i * 0.45) / 0.4)
        if p <= 0:
            continue
        x = MARGIN_X + i * colw
        y = 560 + (1 - p) * 40
        font(cr, 46, "bold")
        draw_text(cr, item["top"], x, y, GREY, p)
        font(cr, 150, "bold")
        draw_text(cr, item["big"], x, y + 170, RED if item.get("red") else WHITE, p)
        font(cr, 42, "normal")
        for li, ln in enumerate(wrap(cr, item.get("bottom", ""), colw - 30)):
            draw_text(cr, ln, x, y + 250 + li * 52, WHITE, p)
    if os_.get("title"):
        headline(cr, os_["title"], t, SAFE_TOP, size=64)


def v_counter(cr, b, t, dur):
    os_ = b["on_screen"]
    val = os_["to"] * ease_in_out(t / max(0.6, dur * 0.55))
    s = os_.get("prefix", "") + f"{int(round(val))}" + os_.get("suffix", "")
    font(cr, 230, "bold")
    draw_text(cr, s, MARGIN_X, 820, WHITE)
    font(cr, 60, "bold")
    for i, ln in enumerate(wrap(cr, os_.get("label", ""), W - 2 * MARGIN_X - SAFE_RIGHT)):
        draw_text(cr, ln, MARGIN_X, 930 + i * 74, RED if i == 0 and os_.get("label_red") else WHITE,
                  ease_out((t - 0.5) / 0.4))
    if os_.get("title"):
        headline(cr, os_["title"], t, SAFE_TOP, size=64)


VISUALS = {"title": v_title, "page": v_page, "type": v_type, "compare": v_compare, "counter": v_counter}


# ---------------------------------------------------------------- end card
_logo_cache = {}


def logo_surface(width):
    if width not in _logo_cache:
        png = cairosvg.svg2png(url=LOGO_REV, output_width=width)
        path = f"/tmp/_logo_{width}.png"
        open(path, "wb").write(png)
        _logo_cache[width] = cairo.ImageSurface.create_from_png(path)
    return _logo_cache[width]


def end_card(cr, t, ep):
    p = ease_out(t / 0.5)
    surf = logo_surface(620)
    lw, lh = surf.get_width(), surf.get_height()
    x = (W - SAFE_RIGHT + 40 - lw) / 2
    y = 640 - lh / 2 + (1 - p) * 30
    cr.set_source_surface(surf, x, y)
    cr.paint_with_alpha(p)
    font(cr, 44, "bold")
    for i, ln in enumerate(ep.get("end_lines", [])):
        tw = text_w(cr, ln)
        draw_text(cr, ln, (W - SAFE_RIGHT + 40 - tw) / 2, 1000 + i * 64, WHITE if i == 0 else GREY,
                  ease_out((t - 0.3 - i * 0.15) / 0.4))


def small_logo(cr):
    surf = logo_surface(220)
    cr.set_source_surface(surf, W - SAFE_RIGHT - 220 - 10, SAFE_BOTTOM - surf.get_height() + 40)
    cr.paint_with_alpha(0.9)


# ---------------------------------------------------------------- render
def build_audio(ep, beats, out_dir):
    parts = []
    for b in beats:
        parts += ["-i", b["audio"]]
    n = len(beats)
    filt = "".join(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,apad=pad_dur={PAD_AFTER_BEAT}[a{i}];" for i in range(n))
    filt += "".join(f"[a{i}]" for i in range(n)) + f"concat=n={n}:v=0:a=1,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,apad=pad_dur={END_CARD}[v]"
    voice = os.path.join(out_dir, "voice.wav")
    subprocess.run(["ffmpeg", "-y", "-v", "error", *parts, "-filter_complex", filt, "-map", "[v]",
                    voice], check=True)
    return voice


def render(ep_path, out_dir):
    install_fonts()
    ep = json.load(open(ep_path))
    base = os.path.dirname(os.path.abspath(ep_path))
    os.makedirs(out_dir, exist_ok=True)
    beats = ep["beats"]
    for b in beats:
        b["audio"] = os.path.join(base, b["audio"]) if not os.path.isabs(b["audio"]) else b["audio"]
        b["dur"] = probe_duration(b["audio"]) + PAD_AFTER_BEAT
    timeline, t0 = [], 0.0
    for b in beats:
        timeline.append((t0, b))
        t0 += b["dur"]
    total = t0 + END_CARD
    preview_only = os.environ.get("PREVIEW_ONLY") == "1"
    voice = None if preview_only else build_audio(ep, beats, out_dir)

    silent = os.path.join(out_dir, "video_silent.mp4")
    tmp = silent + ".part.mp4"
    ff = None if preview_only else subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgra",
                           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264",
                           "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", tmp],
                          stdin=subprocess.PIPE)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    nframes = int(math.ceil(total * FPS))
    preview_at = set(int(x * FPS) for x in ep.get("preview_seconds", []))
    for f in range(nframes):
        if preview_only and f not in preview_at:
            continue
        tt = f / FPS
        cr = cairo.Context(surf)
        cr.set_source_rgb(*BLACK)
        cr.paint()
        if tt >= total - END_CARD:
            end_card(cr, tt - (total - END_CARD), ep)
        else:
            for start, b in reversed(timeline):
                if tt >= start:
                    lt = tt - start
                    # slow push-in for life
                    s = 1 + 0.03 * (lt / b["dur"])
                    cr.save()
                    cr.translate(W / 2, 760)
                    cr.scale(s, s)
                    cr.translate(-W / 2, -760)
                    VISUALS[b["visual"]](cr, b, lt, b["dur"])
                    cr.restore()
                    if b.get("voice") and b.get("captions", b["visual"] != "title"):
                        draw_caption(cr, b["voice"], lt, b["dur"] - PAD_AFTER_BEAT)
                    small_logo(cr)
                    break
        surf.flush()
        if ff:
            ff.stdin.write(bytes(surf.get_data()))
        if f in preview_at:
            surf.write_to_png(os.path.join(out_dir, f"preview_{f // FPS:02d}s.png"))
    if preview_only:
        print("previews written to", out_dir)
        return
    ff.stdin.close()
    ff.wait()
    if ff.returncode != 0:
        sys.exit("video encode failed")
    os.replace(tmp, silent)

    final = os.path.join(out_dir, ep["slug"] + ".mp4")
    part = final + ".part.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", silent, "-i", voice,
                    "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                    "-profile:v", "high", "-pix_fmt", "yuv420p",
                    "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
                    "-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709",
                    "-color_trc", "bt709", "-c:a", "aac", "-b:a", "160k", "-shortest",
                    "-movflags", "+faststart", part], check=True)
    os.replace(part, final)
    print(json.dumps({"reel": final, "seconds": round(total, 2)}))


if __name__ == "__main__":
    render(sys.argv[1], sys.argv[2])
