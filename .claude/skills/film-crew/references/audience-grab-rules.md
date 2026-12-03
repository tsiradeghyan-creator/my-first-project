# Audience-grab rules — staging, shot design, light, cut

**Built:** 2026-12-03 · **Status:** unreviewed (given to Tigran as a list in chat, he has not read this file)
**Use:** any film, scene, trailer, ad or reel where the first seconds must hold the viewer. Each department checks
its part before signing off its pass.

**Based on:** standard feature-film craft (Hitchcock on shot size and suspense, Kuleshov, Walter Murch's "In the
Blink of an Eye", common cinematography and blocking practice). §1-5 are written from knowledge. §6 (techniques of
named masters) was checked against sources on 2026-12-03; each line carries its check status. Nothing here was
tested with a generation.

---

## 1. Staging (Director)

1. **Start in the middle.** Open on the action already running. Explanation comes later or never.
2. **Something is wrong in the first frame.** One anomaly the viewer must explain: a wedding dress on a bus, an
   empty chair at a full table.
3. **Want and obstacle in five seconds.** Who wants what, and what is in the way. Both visible, not said.
4. **Suspense over surprise.** Show the viewer the bomb under the table before the characters know. Fifteen
   seconds of dread beat one second of shock.
5. **Blocking is the relationship.** Who stands and who sits, who is higher, who turns their back. When the
   distance between two people changes, the scene has turned.
6. **Three layers of depth.** Foreground, subject, background. Movement toward the camera reads stronger than
   movement across it.
7. **The reaction is worth more than the action.** A face watching the event holds longer than the event.

## 2. Shot design (DP, Camera Operator)

8. **Size equals importance.** The size of an object in the frame matches its weight in the story at that moment
   (Hitchcock). A key in extreme close-up says "this key matters".
9. **Contrast between neighbours.** Wide next to extreme close-up. Two neighbouring shots never share size and
   angle.
10. **One shot, one piece of information.** If the viewer must read two things, make two shots.
11. **Angle with a meaning.** Low for power, high for weakness, eye level for trust. Tilted only when the world of
    the scene is off balance.
12. **The camera moves for a reason.** It follows a person or a feeling. A slow push-in belongs to the moment of
    decision; otherwise the camera stands.
13. **Eye-trace.** Put the point of interest in the same place of the frame on both sides of a cut. The faster the
    cutting, the closer to the centre.
14. **Leave room.** Space in front of the look and the movement. Take it away on purpose to make the frame tight.

## 3. Light (DP)

15. **The eye goes to the brightest, most contrasted point.** Put the face or the key object there. Nothing behind
    it is brighter.
16. **Contrast, not brightness.** Light from the side or behind; the camera looks at the shadow side of the face.
    Flat frontal light kills shape.
17. **One named source.** A window, a lamp, a fire, a screen. Light with no source looks generated.
18. **Separate the subject.** A rim of light, or a warm subject on a cold background (or the reverse), or a dark
    figure on a bright wall.
19. **Darkness works.** What is not shown is finished by the viewer. It also hides generation errors.
20. **Light that changes inside the shot.** A door opens, headlights sweep, a cloud passes. The frame is alive
    without any camera move.
21. **Light in the eyes.** A small reflection in the pupil makes a face alive; without it the face is a mask. Take
    it away on purpose for a cold or dead character.

## 4. Cut (Editor, Sound)

22. **Murch's order.** A cut is judged by emotion first (51%), then story (23%), rhythm (10%), eye-trace (7%),
    screen plane (5%), space (4%). Give up the lower ones to keep emotion.
23. **Enter late, leave early.** Cut into the scene after it started and out before it ends.
24. **Cut on movement.** A turn, a step, a hand rising. The cut hides inside the motion.
25. **Face + what it sees = meaning (Kuleshov).** The same face reads as hunger, grief or desire depending on the
    next shot. Two cheap shots make one expensive emotion.
26. **Pattern, then break.** Set a rhythm, speed it up, then stop on one long shot. The break is the accent.
27. **Sound leads.** The next scene's sound arrives before its picture. Silence just before the hit makes the hit.

---

## 5. Quick check for the first five seconds

- Is something already happening in frame one?
- Is there one thing the viewer wants explained?
- Is the brightest point the thing they should look at?
- Do shots one and two differ in size?
- Is there a face reacting within the first three shots?

Five "yes" answers, or the opening is rewritten before any prompt is written.

For voiceover- and music-driven reels, read `narrated-reel-rules.md` next to this file.

---

## 6. Techniques of named masters

Status marks: **[S]** a source read on 2026-12-03 says it (list in §7) · **[V]** a well-known video essay or
secondary page exists on it, the content was not read line by line · **[K]** from knowledge, not checked.
A name here is a technique to borrow, never a film to copy. For a whole film in one director's manner, use the
style cards in `styles/` instead.

### Staging

- **Spielberg, the oner [V].** One unbroken shot in which actors and camera move so the frame becomes a wide, then
  a two-shot, then a close-up. *Use:* write the opening composition and the closing composition of the shot
  separately, with one move between them. In a video model, ask for one continuous move only.
- **Kurosawa, movement in every frame [V].** When people stand still, the weather moves: rain, wind, smoke, fire,
  flags, crowds. *Use:* give every static shot one moving element behind the subject.
- **Fincher, camera tied to the body [V].** The camera moves exactly as far and as fast as the actor and stops
  when the actor stops; handheld is rare. It reads as a cold, all-seeing eye. *Use:* "locked-off; the camera moves
  only with the character and settles with them".
- **Bong Joon-ho, lines and levels [S].** In Parasite the rich and the poor are split by a line in the frame (a
  glass edge, a wall corner) and class is shown by height: stairs, basements, a hill. Water runs downward to the
  poor. *Use:* pick one line or one level difference and keep it for the whole piece.
- **Leone, stretched time [V].** Before violence, a long wait built from extreme close-ups of eyes and very wide
  shots side by side; the violence itself is short. *Use:* three or four silent shots before the event, one for it.
- **Coens with Deakins, inside the conversation [S].** Dialogue is shot on a 27 mm or 32 mm lens placed close,
  between the two people, so the viewer sits at the table. *Use:* "27 mm, camera between the speakers, single on
  each", not a long-lens over-the-shoulder.

### Storyboard and pre-production

- **George Miller, Mad Max: Fury Road [S].** About 3,500 storyboard panels, drawn with Mark Sexton and others,
  before a conventional script. The film was told in pictures first.
- **Bong Joon-ho [S].** Draws every shot himself and films only what is drawn, with no master shots or coverage.
  Parasite has about 960 cuts. He says he storyboards to quiet his own anxiety. *Use:* generate only the shots that
  are on the board; no "spare angles".
- **Hitchcock, a correction [S].** The claim that he storyboarded every shot and never changed it is a legend he
  and the studios helped spread; Bill Krohn's "Hitchcock at Work" shows scenes changing on set. Take from him the
  rules in §1-2 (size equals importance, suspense over surprise), not the myth.
- **Ridley Scott, "Ridleygrams" [S].** Draws his own boards, with light and atmosphere in them, and keeps drawing
  on set.
- **Kurosawa [V].** Painted Kagemusha and Ran scene by scene while the money was not there. Boards with colour
  and light, not only composition.
- **Pixar colour script [S].** A row of small paintings of the key story moments that sets light, colour and mood
  for the whole film before production; Ralph Eggleston made the first for Toy Story. *Use:* one strip of 8-12
  colour thumbnails for the whole reel before the first generation. This is the cheapest fix for colour drift.
- **Villeneuve [S for the boards, K for the rest].** Boards every film with Sam Hudecki (Arrival, Blade Runner
  2049, Dune). His frames often set one small human against one huge object, with empty space around both.

### Light

- **Roger Deakins [S].** Light motivated by a source that is in the frame; often a single one (one bulb, one lamp).
  Household bulbs, bare tubes. For loneliness he advises a motionless figure in silhouette against a bright window
  while the city moves around. "People confuse pretty with good cinematography." *Use:* name the one source, then
  take light away until only the needed part is lit.
- **Gordon Willis, The Godfather [S].** Overhead light, eyes left in shadow. The viewer cannot read what the man
  thinks. *Use:* "soft top light, eye sockets in shadow, no fill".
- **Lubezki, The Revenant [S].** Shot only with natural light and period firelight, handheld and close, walking
  with the actors, on wide lenses (exact focal lengths not confirmed here). *Use:* "available light only, low sun
  behind the subject, wide lens close to the face".
- **Storaro [S].** Colour as drama: in The Last Emperor each stage of a life has its colour. *Use:* give each
  character or chapter one colour and say what it means in the bible.
- **Kubrick, Barry Lyndon [S].** Candlelit interiors shot by real candles on Zeiss 50 mm f/0.7 lenses, with John
  Alcott. *Use:* "lit only by the candles in frame, shallow focus, warm falloff into black". One-point perspective
  as his habit **[K]**.
- **Kaminski for Spielberg [V].** Hard backlight through haze, blown-out windows, shafts and halos. *Use:* "hard
  backlight through light haze, window overexposed, rim on the shoulders".

### Cut

- **Walter Murch [S].** The six criteria in §4, in that order. And the blink: people blink when a thought ends or
  a feeling shifts, so cut where the viewer would blink.
- **Thelma Schoonmaker [S].** "The priority is absolutely on the best take for performance", continuity comes
  second. *Use for AI:* choose the take with the best face and motion; do not throw it out for a cup that moved.
- **Margaret Sixel, Fury Road [S].** About 2,700 cuts from 480 hours of footage, and it stays readable because the
  point of interest is in the centre of every frame ("keep the crosshairs on her nose"). *Use:* any reel faster
  than one shot per second is framed in the centre.
- **Eisenstein [K].** Two shots that collide make a third meaning that is in neither.
- **Kurosawa [K].** Cuts on movement, and cuts along the same axis from wide to close.
- **Tarkovsky [K].** Rhythm comes from time passing inside the shot, not from how often you cut. A long shot holds
  if something in it changes slowly.

Two notes from the deeper pass of the same day: Murch says his percentages are partly a joke (the order is what
matters), and a cut-off excerpt suggests Miller later criticised the Fury Road boards (not verified). About 200
more techniques, by department, are in `masters/` next to this file.

### Five to take first for AI work

1. Pixar colour script before the first generation.
2. Bong's rule: generate only what is on the board.
3. Kurosawa's moving background for static shots.
4. Deakins's single named source and the silhouette.
5. Sixel's centre framing for anything fast.

---

## 7. Sources for §6 (read 2026-12-03)

- Murch: excerpt of "In the Blink of an Eye" at blogs.ischool.berkeley.edu/i290-viznarr-s12/the-rule-of-six-walter-murch/
- Schoonmaker: filmcomment.com/interview-thelma-schoonmaker/
- Storaro: filmcomment.com/interview-vittorio-storaro/
- Deakins: theparisreview.org/blog/2017/05/09/master-light/
- Lubezki: theasc.com/article/wrap-shot-the-revenant/ and arri.com/news-en/alexa-xt-and-alexa-65-on-the-revenant-
- Fury Road: vashivisuals.com/the-editing-of-mad-max-fury-road/ and alltherightmovies.com (40 facts page)
- Parasite: filmmakersacademy.com/look-of-parasite/ and openculture.com (Bong's storyboards, 2020)
- Coens: openculture.com (shot / reverse shot, 2016), quoting the Every Frame a Painting essay
- Hitchcock: en.wikipedia.org/wiki/Alfred_Hitchcock, section on storyboards, citing Bill Krohn
- Pixar: publisher's description of "The Art of Pixar: The Complete Colorscripts"
- Ridley Scott: fountaindale.org/ridley-scott-and-the-art-of-storyboarding/
- Willis, Kubrick, Kaminski, Kurosawa's paintings, Hudecki: search excerpts only (American Cinematographer and
  cinema pages on social networks, two lighting blogs, a school page). Enough to confirm the fact, not a quote.
- Not read: the Every Frame a Painting videos on Spielberg, Kurosawa and Fincher (titles confirmed, content from
  memory).
