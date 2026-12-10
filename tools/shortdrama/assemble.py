#!/usr/bin/env python3
"""Assemble one short-drama episode from an edit list.

    python3 tools/shortdrama/assemble.py projects/<show>/episodes/ep01/edit.csv \
        [--music track.mp3] [--music-db -18] [--size 1080x1920] [--fit crop|pad] [--fps 30]

edit.csv columns (header row required):
    file   clip path, relative to the csv's folder (or absolute)
    in     start inside the clip, seconds (empty = 0)
    out    end inside the clip, seconds (empty = clip end)
    sub    subtitle text shown over this clip (empty = none); use | for a line break
    mute   1 = drop the clip's own sound (empty = keep)

Writes next to the csv:
    <ep>_vertical_subs.mp4   subtitles burned in (TikTok / Reels / Shorts)
    <ep>_clean.mp4           no subtitles (YouTube long cut, re-use)
    <ep>.srt                 subtitles as a file (YouTube CC)
Sound is normalised to -14 LUFS. Armenian fonts come from reels/engines/fonts.
"""
import argparse, csv, json, os, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FONTS = os.path.join(ROOT, "reels", "engines", "fonts")
FONT_NAME = "Montserrat arm"


def run(cmd):
    p = subprocess.run(cmd, capture_output=True, text=True)
    if p.returncode != 0:
        sys.exit("ffmpeg failed:\n" + " ".join(cmd) + "\n" + p.stderr[-1500:])
    return p


def probe(path):
    out = run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type",
               "-of", "json", path]).stdout
    j = json.loads(out)
    kinds = {s["codec_type"] for s in j.get("streams", [])}
    return float(j["format"]["duration"]), "audio" in kinds


def ts_srt(t):
    ms = int(round(t * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"


def ts_ass(t):
    cs = int(round(t * 100)); h, cs = divmod(cs, 360000); m, cs = divmod(cs, 6000); s, cs = divmod(cs, 100)
    return f"{h}:{m:02}:{s:02}.{cs:02}"


def font_family():
    """Ask fontconfig for the family name of the bundled Armenian font; fall back to the constant."""
    f = os.path.join(FONTS, "Montserratarm-Bold.otf")
    try:
        out = subprocess.run(["fc-scan", "--format", "%{family}", f], capture_output=True, text=True).stdout
        return out.split(",")[0].strip() or FONT_NAME
    except FileNotFoundError:
        return FONT_NAME


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("edit")
    ap.add_argument("--music")
    ap.add_argument("--music-db", type=float, default=-18.0)
    ap.add_argument("--size", default="1080x1920")
    ap.add_argument("--fit", choices=["crop", "pad"], default="crop")
    ap.add_argument("--fps", type=int, default=30)
    a = ap.parse_args()

    W, H = map(int, a.size.split("x"))
    base = os.path.dirname(os.path.abspath(a.edit))
    ep = os.path.basename(base)
    rows = [r for r in csv.DictReader(open(a.edit, encoding="utf-8")) if (r.get("file") or "").strip()]
    if not rows:
        sys.exit("edit.csv has no clips")

    if a.fit == "crop":
        vf = f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}"
    else:
        vf = f"scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:black"
    vf += f",fps={a.fps},format=yuv420p,setsar=1"

    tmp = tempfile.mkdtemp(prefix="sd_")
    parts, subs, t = [], [], 0.0
    for i, r in enumerate(rows):
        src = r["file"].strip()
        src = src if os.path.isabs(src) else os.path.join(base, src)
        if not os.path.exists(src):
            sys.exit(f"row {i + 1}: clip not found: {src}")
        dur, has_audio = probe(src)
        t_in = float(r.get("in") or 0)
        t_out = float(r.get("out") or dur)
        if not (0 <= t_in < t_out <= dur + 0.05):
            sys.exit(f"row {i + 1}: in/out {t_in}-{t_out} outside clip length {dur:.2f}s")
        length = t_out - t_in
        out = os.path.join(tmp, f"p{i:03}.mp4")
        cmd = ["ffmpeg", "-y", "-v", "error", "-ss", f"{t_in}", "-t", f"{length}", "-i", src]
        keep = has_audio and (r.get("mute") or "").strip() != "1"
        if not keep:
            cmd += ["-f", "lavfi", "-t", f"{length}", "-i", "anullsrc=r=48000:cl=stereo"]
        cmd += ["-map", "0:v:0", "-map", "0:a:0" if keep else "1:a:0", "-vf", vf,
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "16",
                "-c:a", "aac", "-ar", "48000", "-ac", "2", "-shortest", out]
        run(cmd)
        real, _ = probe(out)
        text = (r.get("sub") or "").strip()
        if text:
            subs.append((t + 0.05, t + real - 0.05, text))
        parts.append(out)
        t += real

    lst = os.path.join(tmp, "list.txt")
    open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    joined = os.path.join(tmp, "joined.mp4")
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", joined])

    # sound: clip audio (+ music under it), then -14 LUFS
    clean = os.path.join(base, f"{ep}_clean.mp4")
    if a.music:
        af = (f"[1:a]volume={a.music_db}dB,afade=t=out:st={max(t - 1.5, 0):.2f}:d=1.5[m];"
              f"[0:a][m]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]")
        run(["ffmpeg", "-y", "-v", "error", "-i", joined, "-stream_loop", "-1", "-i", a.music,
             "-filter_complex", af, "-map", "0:v", "-map", "[a]", "-c:v", "copy",
             "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", f"{t:.3f}", clean])
    else:
        run(["ffmpeg", "-y", "-v", "error", "-i", joined, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
             "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", clean])

    report = [f"{ep}: {len(parts)} clips, {t:.1f} s", f"clean: {clean}"]
    if subs:
        srt = os.path.join(base, f"{ep}.srt")
        with open(srt, "w", encoding="utf-8") as f:
            for n, (s, e, text) in enumerate(subs, 1):
                f.write(f"{n}\n{ts_srt(s)} --> {ts_srt(e)}\n{text.replace('|', chr(10))}\n\n")
        size = int(H * 0.04)
        ass = os.path.join(tmp, "subs.ass")
        with open(ass, "w", encoding="utf-8") as f:
            f.write("[Script Info]\nScriptType: v4.00+\n"
                    f"PlayResX: {W}\nPlayResY: {H}\nWrapStyle: 0\nScaledBorderAndShadow: yes\n\n"
                    "[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, "
                    "BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, "
                    "Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"
                    f"Style: D,{font_family()},{size},&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,1,0,0,0,100,100,0,0,1,"
                    f"{max(size // 14, 3)},1,2,{int(W * 0.08)},{int(W * 0.08)},{int(H * 0.2)},1\n\n"
                    "[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n")
            for s, e, text in subs:
                f.write(f"Dialogue: 0,{ts_ass(s)},{ts_ass(e)},D,,0,0,0,,{text.replace('|', chr(92) + 'N')}\n")
        burned = os.path.join(base, f"{ep}_vertical_subs.mp4")
        run(["ffmpeg", "-y", "-v", "error", "-i", clean, "-vf", f"ass={ass}:fontsdir={FONTS}",
             "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-c:a", "copy", burned])
        report += [f"subs:  {burned}", f"srt:   {srt}"]
    print("\n".join(report))


if __name__ == "__main__":
    main()
