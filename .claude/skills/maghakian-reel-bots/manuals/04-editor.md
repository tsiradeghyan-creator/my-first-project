# 04 — Editor (Մոնտաժող)

Job: render the reel. One job, end to end.

## Steps
1. `PREVIEW_ONLY=1 python3 engine/render_reel.py episode.json out` — draws only the frames listed in preview_seconds. Look at every preview frame at phone size (360×640). Check: no empty boxes instead of Armenian letters, nothing outside the safe zone, headline not touching captions, one red accent per screen, logo is the real file.
2. Fix episode.json (shorter text, different visual) until previews pass. Do not edit the engine during a nightly run; write engine bugs into the report for Tigran.
3. Full render: `python3 engine/render_reel.py episode.json out` (about 20–40 s for a 30 s reel).
4. Check with ffprobe: h264, 1080×1920, yuv420p, color_range=tv, bt709, one aac stream. Pull one frame from the middle and look at it.
5. Hand over: reel path, preview contact sheet, ffprobe line.
