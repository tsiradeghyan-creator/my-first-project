# Reference frame breakdown — frame → JSON → prompt

**Added:** 2026-12-02 · **Asked by:** Tigran ("add this method to film-crew as a permanent step")
**Use:** every time a brief comes with a reference frame (a film still, a photo, a screenshot, a link to one), or
says "like this shot", "same light", "same staging", "same lens". Run it before the Director's pass, in single-shot
mode and in full mode. One breakdown per reference frame.

The point: a reference is not a mood. It is a set of decisions (where the people stand, where the light comes
from, how high the camera is). Write those decisions down first, then build a new frame from them.

---

## Step 1 — open the frame alone, at the largest size you can get

- Look at the single frame, not at a contact sheet. A sheet of 20 small frames gives general notes only.
- Record the size you read it at. Below about 1000 px wide, lens, focus depth and fine texture are estimates:
  write `_estimate` on those fields and say so to the user.
- Note what kind of picture it is: screen capture (the film's own framing) or publicity still (the set
  photographer's framing, often a different lens and position).

## Step 2 — write the JSON

Fill every field from what is visible. No film title, director or actor names inside the values.

```json
{
  "source": "kind of image, aspect ratio, size it was read at",
  "staging": {
    "hero": "who, where in frame (thirds), which plane, facing which way, doing what",
    "hero_size": "share of frame height",
    "mass": "other people or objects: how many, what shape they make, what they do",
    "object": "the main prop or structure: position, tilt, what connects it to the people",
    "logic": "who is still, who moves; the path the eye takes"
  },
  "composition": {
    "horizon": "height and tilt",
    "sky_or_ceiling": "share of frame, empty or busy",
    "foreground": "what fills the lower part, how dark",
    "depth_planes": ["near to far, one item per plane"],
    "balance": "what weighs against what; the diagonals",
    "negative_space": "where the empty part of the frame is and what job it does",
    "leading_lines": "which lines lead the eye, and to what"
  },
  "light": {
    "source": "what it is and where (in or out of frame, clock position, height)",
    "quality": "hard or soft, and why (haze, cloud, window, bare flame)",
    "direction": "front, side, back; where the shadows fall",
    "fill": "what lights the shadow side (sand, snow, wall, nothing)",
    "brightest": "the brightest thing in frame",
    "darkest": "the darkest thing in frame"
  },
  "air": "dust, haze, smoke, rain, breath, or clear; what it does to the far planes",
  "palette": ["three to six colours in plain words", "and what is absent"],
  "grade": "saturation, contrast, how highlights and blacks behave near and far",
  "camera": {
    "height": "relative to a body in frame",
    "angle": "level, tilted up or down",
    "lens_estimate": "wide, normal or long, with a focal-length range and the visible reason",
    "focus": "deep or shallow, where the plane sits",
    "movement_implied": "locked, drifting, handheld, tracking"
  },
  "texture": "how surfaces answer the light: matte, wet, dusty, polished",
  "mood": "one line: what the frame makes the viewer feel, and by what means"
}
```

## Step 3 — physics check

Before writing the prompt, make the frame hold together physically. Models copy words, viewers notice physics.

- **Shadows agree with the source.** Low sun at back-right means long shadows toward camera-left. Say both.
- **Air explains the distance.** If far planes are pale, name the haze, dust or smoke that causes it.
- **Reflections match the surface.** Wet sand, rippled water and polished stone each reflect differently.
- **Weight shows in bodies.** A heavy thing being moved needs taut ropes, leaning bodies, braced feet.
- **Lens and focus agree with the light.** Deep focus in bright light is believable; deep focus by one candle
  is not. Shallow focus needs a longer lens or a close subject.
- **Materials answer the light.** Wool absorbs, dull bronze glows softly, water and wet skin carry the highlights.
- **Numbers need a visible sign.** "Tilted sixty degrees" is often ignored; add "only half raised, clearly not yet
  upright, long shadow on the water".

Do not put science words in the prompt ("physically accurate", "quantum", "ray-traced"). Describe the visible
result instead.

## Step 4 — decide what is kept and what is replaced

Split the JSON into two lists and show them to the user in one or two lines.

- **Kept (the craft):** staging logic, composition, light, air, palette, grade, camera, texture.
- **Replaced (the content):** who the people are, the period, the place, the object, the story beat.

Never rebuild the same scene with the same subject. A reference governs light, staging, lens and style; it does
not govern identity or story (see `prompt-craft.md` §2, asset roles). If the user wants the same subject too, say
that the result would be a copy of someone else's frame and offer an original subject with the same craft.

## Step 5 — hand over

- The JSON becomes the DP's and Designer's input; the Director writes the new beat on top of it.
- The crew passes are short: each department only states what it takes from the JSON and what it changes.
- The model skill (`banana-pro-director-2.0`, `seedance-25-director`, `cinema-worldbuilder-pro-2.0`,
  `gpt-image-prompting`) writes the final prompt as prose. The JSON is a working document, not the prompt, unless
  the target model is known to prefer JSON input.
- In chat, show the JSON, the kept / replaced split and the whole final prompt in one fenced block.
- Say "expected", not "tested", until a generation has been run. Add two or three things to check in the result
  (for example: hero stays small and off-centre; the crowd stays one thin band; no blue in the sky).

## Several reference frames

- One JSON per frame. Then one line per field saying which frame wins ("light from A, staging from B").
- For a film's whole look, break down three to five of its screen captures and keep only the fields that repeat.
  That repeat is the style; the rest belongs to single scenes.

## Worked example

First run, 2026-12-02: one official screen capture of a 2026 sea epic, read at 600×337 (lens and focus marked as
estimates). Kept: a still rider small at the left third, a thin band of men hauling ropes, a tilted mass at the
right third, low hazy back-side sun, warm monochrome with no blue, low camera at horse-chest height, medium-long
lens, deep focus. Replaced: Bronze Age Armenian highland, a lake shore, men raising a fish-shaped basalt dragon
stone. After review, the tilt and the faceless far figures were strengthened with visible signs (step 3, last
bullet).
