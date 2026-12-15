# 04 — Editor (Մոնտաժող)

Job: turn the script into motion graphics where every key word has its own visual, and render the reel. One job, end to end.

## Rule from Tigran (2026-12-15)
Plain text on black is not a style. Every key word gets an object, a number or a change on screen: a page that becomes a screen, a counter that lands, letters in equal boxes, a scale that levels. Frames move all the time (camera push, drifting grid, grain); a red sweep crosses the frame at every beat change.

## Steps
1. Word timings: `python3 engine/align.py episode.json` → timeline.json (word start/end from the voice files).
2. Shot list: in episode.json `shots`, each shot = one kit, the word it lands on (`in: [beat, word]`, 1-based), when it leaves (`out`), and its params. Aim for a new visual every 0.6–1.2 s. Kits in `engine/motion.html`:
   - `tag` series label · `stack` script pile (cover title, riffle, live page count) · `eye` drawn eye + red strike · `chip` label · `counter` number/time that counts and lands (prefix like «≈ ») · `film` film strip · `pageScreen` page that morphs into a 16:9 screen with a play bar · `type` typed mono text with red cursor · `slam` big word that hits · `ruler` red measure · `cells` letters in equal-width boxes · `pagesEqual` pages filling at the same rate + red bar · `bars` time bars per page type · `balance` scale that tilts then levels · `pileGrow` book block growing · `bookmark` save mark that fills red · `tense` line struck in red, replaced by a new line with a red word.
   - New idea that no kit covers: add a kit to motion.html (draw from time only, ease-out in, ease-in out), never fake it with plain text.
   - `hits`: words where the camera kicks. `sfx`: CC0 sounds from the repo `reels/engines/reel/audio` (thud, paper, typewriter, camera click, whoosh at beat changes, cinematic hit on the logo), −8…−17 dB under the voice. No cheap blips, no 8-bit.
3. Previews: `python3 engine/render_motion.py episode.json out --preview 1.2 4.4 …` (one time per beat + every big move). Look at each at phone size: no glyph boxes, nothing over the captions (y > 1270) or in the right 120 px, no empty frame longer than 0.5 s, one red accent per screen.
4. Full render: `python3 engine/render_motion.py episode.json out` (≈3 min for 40 s). Armenian text is always Montserrat Armenian; mono only for Latin and numbers.
5. Check: ffprobe (h264, 1080×1920, yuv420p, tv range, bt709, aac), loudness about −14 LUFS with true peak below −1.5 dB, a contact sheet every 2 s.
6. Hand over: reel path, contact sheet, ffprobe line.

`engine/render_reel.py` (static kinetic type) is the old fallback; use it only if Chrome is missing.
