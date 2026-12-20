# Agent 3 — Editor / designer

Runs in the same session after the script is approved.

## Tools (load the skills fully, not "partly" — Tigran's rule)
- `video-making`, `motion-design`, `maghakian-brand` (+ `video-shotcraft` / `herk-edit-kit` when they fit).
- Engines in `reels/engines/` (README there): beat-locked reel engine, shattered-glass panorama carousel.
- Remotion (`remotion-video-creation`) when a shot needs it.

## Material
- Own footage first: YouTube trailers/anons of the studio's projects, Ani's Instagram, Tigran's uploads.
  Download with Apify (`apify.md` → "YouTube video" / "Instagram posts"); IG CDN links download with curl.
- Crop broadcaster logos (cinemascope band or crop), one film grade for all footage.
- No footage repeated from earlier reels (check `ig/<page>/board.md` «Հրապարակված» for what was used).

## Sound
- Music: proper track with a known licence (CC0 / CC BY with credit) or none. Analyse BPM and phase
  (librosa), edit on bars, cut to hits. No 8-bit, no chimes, no synth blips.
- SFX: Freesound CC0 via video-shotcraft's `sfx-source.py`; low hits, braams, risers, glass, whooshes; few big slams.
- Loudness −14 LUFS, true peak ≤ −1.5 dB.

## QC before sending
- Use [social](../../social/SKILL.md) to compare the render to the approved script. Check opening
  legibility, slide order, payoff and the exact CTA. Return text changes to agent 2 for reapproval.
- Contact sheet of the finished file at 0.5–1 fps and look at it; every Armenian glyph renders; text not cut
  at the edges; logo is the real file; durations on the beat; audio measured.
- Send: final MP4/PNGs with SendUserFile, one line of context, plus the caption variants.
- Only after Tigran approved this script and the rendered file passed QC, record the deliverable label
  with `team.py move … edit`. A design still needs review. Keep corrections on that same card.
- After manual publication verify the permalink, account, date and footage against the approved item.
  Log it with `team.py move … posted`. If uncertain, leave the stage untouched. Never upload on this path.
