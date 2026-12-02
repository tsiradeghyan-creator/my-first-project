# Photoreal micro-detail vocabulary

**Added:** 2026-12-02 · **Why:** Tigran sent an Instagram carousel (@viktoririi, 30 Nov 2026, "prompt codes for
photorealism", written for Nano Banana) and asked to analyse it and to pay attention to descriptions of this kind.
**Use:** close-ups, detail portraits (Mode 4), face locks, macro inserts, and any still where the face or a
material fills more than a third of the frame. Read together with the flattering-realism ceiling in
`full-guide.md`; that ceiling still wins.

Source text was read by OCR from slides 2-8 (slide 1 is the cover, slide 9 an advert). Slide 7 was partly
unreadable; only three of its lines survived.

---

## 1. What the post does, and why it works

Each line is two or three words naming **one small physical fact on one part of the body**: where the light
catches, where the surface is uneven, where two sides differ. It never says "realistic", "detailed" or "8K".
Three ideas repeat on every slide:

1. **Asymmetry.** Eyelids, lips, lashes, curls: one side differs slightly from the other. Generated faces fail
   by being mirror-perfect.
2. **Irregularity.** Lashes of different length, uneven skin tone, random flyaways, soft uneven lip edge.
3. **Moisture and light response.** Wet waterline, lip moisture, catchlights, hair backlit, light going into the
   skin and falling off.

The same three ideas can be applied to anything: a hand, a sleeve, a wall, a sword.

## 2. The lists from the post (English phrase, by zone)

**Eyes.** Radial iris texture · Moist waterline · Subtle scleral veins · Natural catchlights · Irregular
eyelashes · Subtle eyelid asymmetry

**Skin.** Visible skin pores · Uneven skin tone · Subtle skin imperfections · Natural skin redness · Fine skin
creases · Unretouched skin texture

**Facial hair (vellus).** Fine facial hair · Natural peach fuzz · Backlit facial hair · Individual hair strands ·
Subtle hair shadows

**Lips.** Vertical lip lines · Subtle lip creases · Natural lip pigmentation · Slight lip asymmetry · Subtle lip
moisture · Soft irregular lip contours

**Hair.** Individual hair strands · Random flyaway hairs · Natural hairline · Irregular curl pattern · Subtle
frizz · Natural specular highlights

**Micro-details (slide 7, partial).** Visible fabric fibers · Realistic fabric weave · Microscopic dust particles

**Light.** Hard directional sunlight · Natural contact shadows · Subsurface scattering · Realistic light falloff ·
Physically accurate reflections

## 3. Same method, zones the post leaves out (our additions)

**Hands.** Knuckle creases · Fine hair on the back of the hand · Visible veins and tendons · Uneven nail length,
pale half-moons, a little dirt under one nail · Dry skin at the cuticle · Fingerprint ridges at macro distance

**Ears, neck, jaw.** Light glowing red through the ear rim · Neck creases · Tendon under the jaw · Stubble at
uneven density · A mole or freckle off-centre

**Teeth and mouth.** Slightly uneven teeth, not pure white · Wet inner lip · Saliva highlight

**Sweat, dirt, age.** Sweat beads at the hairline · Dust stuck to damp skin · Dried blood cracking at the edge ·
Crow's feet only when the face moves · Sun-darkened forearm with a paler upper arm

**Fabric and leather.** Pilling on wool · Frayed hem thread · Stitch holes pulled oval · Crease memory at the
elbow · Leather darkened by handling, cracked at the bend · Lint on dark cloth

**Metal, glass, wood.** Hairline scratches in one direction · Fingerprints on glass · Tarnish in the recesses,
bright on the raised edges · Dust on the top surfaces only · Worn paint at the edges where hands touch

**Environment.** Dust motes in the light shaft · Contact shadow where an object meets the table · Water rings ·
Uneven plaster · Scuffed floor in the walking path

## 4. How to use it in a prompt

- **Pick by distance.** Extreme close-up: 5-7 phrases from the one zone in frame. Portrait: 1-2 from each of
  eyes, skin, hair, plus light. Full body or wide: none of the face lists; use fabric, contact shadows and
  falloff instead. Listing pores for a wide shot wastes words and can coarsen the face.
- **Turn the label into a sentence about this picture.** Not "backlit facial hair" but "the window behind her
  left shoulder lights the fine hair along her jaw". The label is a reminder; the sentence is the prompt.
- **Tie light phrases to a source.** "Hard directional sunlight from high right, short contact shadow under the
  chin" works; "physically accurate reflections" alone does little.
- **Keep the flattering ceiling.** "Uneven skin tone", "skin imperfections" and "natural redness" are the risky
  ones: stacked together they can give blotches or peeling (a commenter under the post reports exactly that).
  Use at most one of them, with "subtle", and keep the existing "fine, soft, even" wording next to it. Skip them
  for beauty, children and clients' faces.
- **Characters with a locked reference:** the reference carries the face. Add only light-response phrases
  (catchlights, backlit vellus hair, subsurface glow at the ear), never phrases that change skin or features.
- **Illustrated or stylised work:** do not use the face lists. The method still helps for materials (paper grain,
  brush edge, uneven ink).
- **Video:** two or three of these are enough; add what moves (a blink wets the waterline, a strand lifts in the
  draught).

## 5. Example

Close portrait, daylight:

```
Close portrait of a woman in her forties by a north window. Soft daylight from camera-left; the far cheek falls
off gently into shade and a small window-shaped catchlight sits high in each eye. Radial texture visible in the
grey-green iris, a thin wet line along the lower lid, lashes of uneven length. Fine, even pore texture on the
nose and cheeks, faint creases at the outer eye, skin matte. The window lights the fine hair along her jaw and a
few flyaways at the temple. Lips slightly asymmetrical with fine vertical lines and a little moisture on the lower
lip. Grey wool collar with visible weave and a single loose fibre. 85mm, shallow focus on the near eye,
photographed not generated.
```
