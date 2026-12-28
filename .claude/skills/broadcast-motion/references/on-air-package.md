# On-air package: what to deliver and to which numbers
The broadcaster's own delivery sheet always wins. Ask for it before the final render.

## Deliverables (choose, do not promise everything)
| Piece | Usual length [house] | Job |
|---|---|---|
| Main title / show open | 20 to 60 s, plus a 5 to 10 s short open | mood, world, names |
| Episode card | 3 to 5 s | number and title |
| Bumper in / out of a break | 3 to 5 s | "we are back" |
| Ident (channel) | 5 to 15 s, with a 3 s version | who is talking |
| Lower third: name, name + role, place, social | 5 to 8 s | who is this |
| Transition / wipe with alpha | 0.5 to 1 s | from replay or scene |
| Promo end page: today / tomorrow / date | 4 to 6 s, extendable | when and where |
| Next / coming up / menu | 5 to 15 s | schedule |
| Credits | by contract | names, readable |
| Social set 9:16 and 4:5: title, caption style, end card, cover | matches the platform | the same show on a phone |
| Sound: theme, 3 s sting, hits | | half of the identity |

**The minimum for selling a series:** 30 s title, 7 s short open, episode card, two lower thirds, end page, 9:16 teaser end card, motion bible.

## Timing of text
- Lower third [guides differ, 3 to 10 s]: our default is 5 to 8 s in all, 15 to 25 frames for the entry at 25 fps. Test: read both lines aloud twice, calmly.
- Two lines at most. Name bigger than role. Armenian names are long: test with the longest real name, not with «Անի».
- Two layers always: safe text above, movement below it. Text itself stays still while read.

## Picture for TV
- Ask for: size, frame rate (Europe is mostly 25p or 50i, our reels are 30), codec, colour (normally Rec.709), alpha (ProRes 4444 or an image sequence), slate, clean version without text.
- Animate at the final frame rate from the start. 30 fps timing converted to 25 stutters and misses the beat: at 25 fps and 120 BPM a beat is 12.5 frames, so use 125 BPM (12 frames) or 100 BPM (15 frames).
- Safe areas, EBU R 95: action inside 3.5 %, graphics and text inside 5 % from each edge. At 1920 x 1080 the 5 % is 96 px at the sides and 54 px at top and bottom.
- Lines thinner than 2 px and small pure-red type flicker or smear on interlaced or compressed video.

## Picture for a reel, 1080 x 1920
- Sources disagree. The strict zone (Meta's advice for ads, as quoted by several guides): top 14 % (about 270 px), bottom 35 % (about 670 px), right about 120 px, sides about 65 px.
- Decision: the key word, face and logo stay inside the strict zone. Decoration and a repeated second line may go lower. Nothing important in the last 320 px.
- Works muted. The first frame is already an event; the last frame meets the first.

## Flashes (ITU-R BT.1702-3, 2023)
- A flash is a pair of opposite brightness changes of 20 cd/m² or more, when the darker picture is under 160 cd/m². More than three flashes in one second over more than a quarter of the screen is not permitted.
- Changes to or from a saturated red count whatever the brightness. **Our red #D90429 is exactly that**: do not alternate red and black or white frames quickly. Red may enter, stay, leave.
- Regular stripes are also a risk (secondary source: more than five light and dark pairs; 40 % of the screen if still, 25 % if moving).
- TV may ask for an approved flash test. Our script is only a pre-check.

## Sound
| For | Loudness | Peak |
|---|---|---|
| TV in Europe, EBU R 128 | -23.0 LUFS; for pieces under about 2 min also short-term not above -18 LUFS | not above -1 dBTP |
| Reels and web [house] | about -14 LUFS | not above -1 dBTP |

Deliver TV with separate music, effects and voice stems. Never reuse the reel mix for TV.

## Hand-over folder
`01_master` · `02_clean` (no text) · `03_alpha` · `04_templates` + fonts list · `05_sound` stems · `06_stills` (cover, styleframes) · `motion-bible` · `qc` report. File names: show_piece_size_fps_version.
