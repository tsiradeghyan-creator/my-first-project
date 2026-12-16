# ep01 «Մեկ էջը ≈ մեկ րոպե» · editorial redesign

The video is drawn in code. Each frame is a pure function of time (`window.seek(t)` in `engine/style_editorial.html`), so a re-render is always frame-exact.

## Render

```bash
pip install playwright        # uses the system Chrome at /usr/bin/google-chrome (or set CHROME=...)

# 7-second muted proof (loops: frame 0 equals frame 7.0)
python3 engine/render_motion.py proof/episode.json out-proof

# full cut, 42.4 s, voice + sound
python3 engine/render_motion.py episode/episode.json out-full

# stills only, to check something quickly
python3 engine/render_motion.py episode/episode.json out-full --preview 3.6 21.0 39.0
```

Both renders produce 1080×1920 video at 24 fps, H.264, yuv420p, bt709. The full cut also has AAC audio at 48 kHz.

## What to edit

All the settings are at the top of `engine/style_editorial.html`.

**Colors**
- `IVORY #F4F0E7`: the paper.
- `INK #30333A`: the graphite ink.
- `COBALT #2339A6`: used only for the one line.

**Layout**
- `ML`, `MR`: the text margins. The right 140 px are kept clear for the Instagram buttons.
- `LIFT`: moves the whole graphic up.
- `CAP_Y`: the subtitle line.

**The page**
- `PAGE_TEXT`: the screenplay text.
- `PG`: the page's position and size.

**The cobalt line**
- It is always the same 64 points.
- Each state is a function: `S.pageUnderline`, `S.h`, `S.tilt`, `S.ribbon`.
- `KEYS` (full cut) and the key list in `proof()` give the moment and length of each change.
- Times can be given in seconds or tied to a word, e.g. `T([4, 7])` is the start of word 7 in beat 4.

**Time scale**
- `AX1`, `AX2`: the axis ends, set so that 0:00 → 3:00 spans 640 px.
- `ROW_A`, `ROW_B`: the two rows.
- 0:30 is 106.7 px and 3:00 is 640 px, a ratio of 6:1.

**Headlines**
- `head(kicker words, word times, bold words, word times, ...)`.
- The size fits the column automatically and never exceeds the maximum.

**Episode and sound**
- `episode/timeline.json`: word timings of the original voice. Do not change these if the audio stays the same.
- `episode/episode.json`: template, logo, fps and three quiet sound cues (`sfx`).

## Fonts

All fonts are from fonter.am and are embedded into the page when it renders.

- **GHEA Mariam** (regular, bold, italic): headlines and subtitles. Every glyph has been checked, including «≈».
- **Montserrat Armenian**: the small labels.
- **FreeMono**: the screenplay page and «Courier».

Noto Serif Armenian, Arian AMU and Braind Amanor were not used, because they have no «≈» glyph.

## Sound

- The voice is the original episode voice: files b1–b6, on the same timings as the master.
- Measured offset from the master: 0 ms.
- `sfx/paper_flick.wav` and `sfx/click.wav` were made with ffmpeg (filtered noise). They are our own.
- No music or third-party assets are used.
- The CC0 sound effects from the old cut were removed, because they were timed to the old animation.

## Logo

The end card uses the real logo, `maghakian-logo-horizontal-dark.svg`. Its red triangle is the only red in the video.
