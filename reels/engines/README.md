# Code engines for reels and carousels (Maghakian)

Built 2026-12-06/07 in Cloud. Python + Pillow + numpy + OpenCV + ffmpeg, no paid generators.
The `editor` agent of `.claude/skills/ig-agents` uses these.

## reel/ — beat-locked 1080x1920 reel engine
- `engine.py` — text/anim helpers (`anim` kinds pop/stamp/left/right/up/cut/fade, `qb()` snaps to the beat grid), clips, grain, brand colours. Set `BPM` for the chosen track.
- `transitions.py` — seam transitions centred on cuts: flash, whip, iris, portal, paper, zoom, leak, glitch, stripes, wipe, cut.
- `render.py` — `python3 render.py preview` (contact sheets) / `python3 render.py render` (scene MP4s → video_only.mp4 + events.json). Impact camera (shake + punch-in + RGB split) on `boom/braam/end` events.
- `audio_mix.py` — music edit on its own beat grid + Freesound CC0 SFX placed by energy peak (AAC priming offset −1024 samples), loudness −14 LUFS.
- `scenes_example_gaghaparits.py` — the «Գաղափարից մինչև եթեր» reel (v2) as a worked example: copy to `scenes.py` and rewrite.
- `prep_shots.sh` — example of cutting cinemascope 1080x452 bands from YouTube trailers (crop removes channel logos) with one film grade. Paths inside are examples.
- `audio/fs-523339.mp3` — "Epic Symphonic Dubstep", SoundFlakes, CC BY 4.0 (credit in caption!). `audio/sfx*/` — CC0 SFX with manifests and credits.

Sound rules from Tigran (2026-12-07): no 8-bit/"Dendy" music, no synth blips or bright chimes ("ծնգլ-ծնգլ"). Trailer-style sound: low hits, braams, sub-booms, risers; few slams.

## carousel-shatter/ — seamless panorama carousel with shattered-glass frames
- `make.py` — 10 × 1080x1350 slides cut from one 10800px panorama; `shatter()` breaks a real frame into Voronoi glass from an impact point; border shards fly off and cross slide seams. Glyph check for Armenian at the end.
- `slide1_video.py` — slide 1 as a 6 s video (intact → impact → glass breaks, headline stamps, glass SFX).
- Needs `frames/` and `mosaic/` with source frames (not committed: footage belongs to the broadcasters).

## fonts/ and logo/
Montserrat Armenian + Bebas Armenian (from fonter.am), real Maghakian signature logo (light).

## carousel-type
Type-only carousel, two colours per slide (rules: memory/design-references.md). `python3 carousel-type/make.py carousel-type/specs/<name>.json <out_dir>`; needs Pillow and numpy.

## logo-film
6 s vertical logo film: the signature stays on the same pixels while flat layouts and 3D objects change on hard cuts. Needs a venv with `bpy numpy pillow`.
1. `python -c "import art; art.decals('<decals>')"` 2. `python objects.py <page|slate|chair|book|light> <decals> <renders> <frames> 100 20`
(slate 0-6; light 0,19; the others 0,2,..,18,19; about 25 s a frame on 4 cores) 3. `python build.py <renders> <out>` cuts, mixes the CC0 sounds, writes mp4, cover, contact sheet.

### logo-film v2 (18.5 s)
3D: `python objects.py <storm|clap|stage> <decals> <renders> 0,1,..,29 67 14` (about 11 s a frame; run `art.script_page('<decals>')` first). Also needs `skia-python opencv-python-headless` and the system package `libegl1`.
Look: `python film2.py <renders> <out> sheet 0,30,60`. Render in parts: `python film2.py <renders> <out> part 0 75` ... up to 555. Then `python film2_audio.py <out>` mixes the sound and writes the mp4.

## logo-film v5 (33.5 s, 2026-12-28; v4, 33.5 s, is at commit 223e2ea; v3, 24.5 s, is at commit 7c1a707)
Same folder, uses the helpers of `film2.py` and the fonts in `/fonts/files`. Order:
1. `art.py` decals and script page, then `objects.py storm|clap` (30 frames each) into one render folder.
2. `python paper.py <drama|melo|comedy|history|family|kids|book> <fonts> <renders> <poses> 70 18` : genres 15 poses, book 30. `<fonts>` is a folder with GAA Gayane cuts named XB.otf, SB.otf, Reg.otf and `logo_white.png` from art.py; set the same folder in `GAYANE` for film5.py. The font is not free, so it is not in this repo.
3. `python paper2.py <window|duo|slate|strings|domino|tower> <fonts> <renders> <poses> 70 16` (15, 15, 15, 23, 23, 23 poses), then `python film5.py <renders> <out> part A B` in pieces that cover 0 to 1005 and `python film5_audio.py <out>` for the mix and the mp4. `film5.py ... sheet f,f,f` gives a contact sheet.
Blender on 4 CPU cores needs roughly 13 s for a paper frame, about 35 minutes in all.
