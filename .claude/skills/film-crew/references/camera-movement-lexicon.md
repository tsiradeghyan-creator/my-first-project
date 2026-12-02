# Camera movement lexicon — precise moves and how to write them for AI

Write every move as **rig + height + start → path + speed + motivation → end**. One dominant move per shot or
timed slice. "Static" is a choice, often the strongest one.

## Base moves

| Move | What it does | Write it as |
|---|---|---|
| Locked-off static | Lets action and composition speak; tension through stillness | "Locked-off tripod shot at eye level; the camera does not move." |
| Pan | Rotates horizontally from a fixed point; follows or reveals | "The camera pans slowly 40° left from the door to the window, following her walk, and settles." |
| Tilt | Rotates vertically; scale, reveal | "Slow tilt up from the boots to the face, ending in a medium close-up." |
| Push-in (dolly in) | Moves toward the subject; growing importance/pressure | "Slow dolly push-in from medium shot to close-up over 6 s, timed with her realisation." |
| Pull-out (dolly out) | Moves away; isolation, reveal of context | "The camera dollies straight back from his face, revealing the empty hall around him." |
| Tracking / trucking | Moves alongside or with a subject | "Lateral tracking shot at walking pace, camera-left of him, hip height, keeping him in the right third." |
| Follow (behind) | Moves behind a subject into space | "Steadicam follows one metre behind her shoulder through the corridor." |
| Lead (in front) | Moves backwards in front of a walking subject | "The camera walks backward ahead of them as they talk, two-shot, constant distance." |
| Crane / jib up/down | Height change; scale, opening/closing | "Crane rises from the table top to a high wide shot of the whole square." |
| Arc / orbit (partial) | Circles around a subject; shift of perspective | "Slow 90° arc to the right around the table, keeping both faces in frame." |
| Handheld | Instability, presence, documentary | "Handheld with slight breathing drift, close, reacting late to movement." |
| Zoom (optical) | Changes focal length, not position; flattens | "Slow optical zoom in from wide to medium, camera position fixed." |
| Rack focus | Shifts attention without moving | "Focus racks from the glass in the foreground to her face in the background." |

## Signature and non-standard moves (use with intent)

| Move | Typical owner (lens) | Write it as |
|---|---|---|
| One-point perspective glide | Kubrick | "Symmetrical one-point-perspective corridor, 18mm wide lens, Steadicam glides forward at hip height at a steady, unhurried pace." |
| Low Steadicam chase | Kubrick (The Shining) | "Steadicam 50 cm above the floor follows the boy's tricycle around the corridor corner, constant speed." |
| Slow reverse zoom from detail | Kubrick (Barry Lyndon) | "Starts on a close detail and slowly zooms out over 10 s to a painterly wide tableau; the camera does not move." |
| Trunk shot | Tarantino | "Low angle from inside an open car trunk, looking up at two men leaning in; sky behind them." |
| Circling dialogue shot | Tarantino (Reservoir Dogs diner) | "Slow continuous circling track around the seated group at table height while they talk." |
| Overhead god's-eye | Tarantino, Wes Anderson, Scorsese | "Directly overhead, top-down 90°, the figure lies centred in frame." |
| Crash / snap zoom | Tarantino (Kill Bill), Wes Anderson, Scorsese | "Sudden fast zoom in to an extreme close-up of her eyes, one beat, then hold." |
| Planimetric lateral track | Wes Anderson | "Camera faces the wall flat-on and tracks laterally left to right at constant speed past rooms like a dollhouse cross-section." |
| Whip pan | Wes Anderson, Scorsese, Spielberg | "Fast whip pan right with motion blur, landing on the second character in a centred medium shot." |
| Spielberg oner | Spielberg | "One continuous shot: the camera dollies and pans as the characters move, re-framing from wide to two-shot to close-up without a cut." |
| Push-in on a face (the reveal) | Spielberg | "Slow push-in on his face as he looks up in awe, backlit, ending in a close-up." |
| Dolly zoom (vertigo) | Hitchcock, Spielberg | "Dolly zoom: the camera dollies back while zooming in, so her face stays the same size and the corridor stretches behind her." |
| Long Steadicam/backstage oner | Scorsese (Goodfellas) | "One unbroken Steadicam shot follows the couple from the street, through the kitchen, into the club." |
| Freeze frame | Scorsese | (edit effect) "The frame freezes on his face mid-laugh." |
| Extreme close-up of eyes ↔ extreme wide | Leone | "Extreme close-up of the gunfighter's eyes, then cut to an extreme wide shot of three tiny figures in the arena." |
| Slow lateral track through elements | Tarkovsky | "Very slow lateral dolly along flooded ruins, water reflecting the light, 20 s, no cut." |
| Step-printed smear motion | Wong Kar-wai | "Handheld, low shutter speed and step-printed motion blur; the crowd smears, the subject stays readable." |
| Frame within a frame through obstructions | Wong Kar-wai | "Observed through a half-open doorway and a hanging curtain; she is framed small in the gap." |
| Precise motivated micro-move | Fincher | "Dolly moves exactly with the actor's step forward and stops when he stops; the move is almost invisible." |
| Impossible glide through objects | Fincher (Panic Room) | "Continuous camera glide through the stair rails and through the handle of the coffee pot, one take." (high AI risk — prefer a mask transition) |
| Monumental slow push | Villeneuve | "Extremely wide shot, a tiny figure in fog before a massive brutalist structure; very slow push-in over 12 s." |
| Static tableau, frontal | Parajanov | "Static frontal camera, flat staging like a living icon; figures face the lens and perform one ritual gesture." |

## Speed words the models follow

"imperceptibly slow", "slow and steady", "unhurried", "constant walking pace", "sudden", "snap", "ease in and
settle", "decelerates to a stop on her face".

## AI risk notes

- Full 360° orbits, very fast moves with several people, and moves through solid objects degrade identity and
  geometry — split them, shorten them, or hide the join with a mask/whip transition.
- Zoom and dolly are different; write "optical zoom, camera position fixed" when you mean zoom.
- Give the end of the move ("…and stops on her hands"): models drift if the move has no destination.

## Four-slot move block (added 2026-12-02)

A scene-free way to write any move, useful when the shot description is already long. Describe the subject, the
action and the place first, then add one block:

`<move name>. Movement: <what the rig physically does, and from where>. Speed: <one pace>. Framing: <what must
stay constant or readable during the move>. End: <the final composition>.`

Example: "dolly in. Movement: the camera moves physically forward in a straight line toward her. Speed: smooth
controlled push. Framing: camera height and lens direction stay the same while the distance closes. End: a
tighter composition on her hands."

Rules that come with it: test one move at a time; never put opposite commands in one clip; state camera motion
and subject motion in separate sentences; clip examples show the character of a move, not a guaranteed result on
every model. Source pattern: mixerai.org/knowledge/camera-movements (46 move cards).

## Moves the tables above did not name

| Move | What it does | Note for the prompt |
|---|---|---|
| Truck left/right | The whole camera travels sideways, lens direction fixed | Different from pan: the scene slides, perspective shifts |
| Pedestal up/down | The whole camera rises or sinks, lens stays level | Different from tilt and from crane (crane travels through open space) |
| Slider | A short, slow truck | Ask for foreground, subject and background layers so parallax shows |
| Push past | Forward move past a close foreground edge or opening | End "inside or beyond the foreground layer" |
| Pass-through | Forward through a surface or barrier into the space behind | Keep the opening centred; high AI risk, see notes below |
| Reverse tracking | Camera backs away in front of a walking subject | Same as "lead"; keep face and body framing stable |
| Low tracking | Travels at ground or below-waist height | Name the low detail: footsteps, wheels, hem of a coat |
| Vehicle tracking / chase | Moves with a vehicle, or follows fast and close | Chase allows "energetic reframing"; vehicle tracking keeps the car locked |
| Snorricam (body mount) | Camera fixed to the actor; the world moves, the face does not | "Subject stays centred and facing the lens while the background swings" |
| Drone push in / pull back | Aerial glide toward or away from a destination | Keep the route readable; end on a named aerial composition |
| FPV drone | Fast, banking flight through gaps | Short clips only |
| Earth zoom-out | Street → city → landscape → planet in one pull | Keep the start point centred the whole way |
| Infinite zoom | Continuous zoom into a centred target until a new world fills the frame | Needs a circular or framed target (a lens, an eye, a window) |
| Tilt-shift miniature | High angle, narrow band of focus, blur above and below | Small precise movement only |
| Locked time-lapse | Fixed camera, time compressed | Same horizon and composition at start and end |

## In-camera and edit techniques (vocabulary from eyecannndy.com)

Viewed 2026-12-02: 24 techniques on the front page, three frames each. The site lists about 130; the full list
is the place to look when a shot needs an idea that is not a camera move.

| Technique | What it looks like | Where it earns its place |
|---|---|---|
| Echo print / step-print | Subject sharp, crowd or background smeared into trails | Isolation inside a crowd; time passing around one person |
| Flash cut / light flash | 1-3 frame inserts, frame edges and sprockets visible | A jolt of memory; music-video energy |
| Double exposure with colour channels | Two faces overlaid in red and cyan | Two states of one character |
| Bolt cam | Robot-arm move that starts wide and lands in a close-up in under a second | A hard emphasis on a look or a line |
| Dolly zoom | Face stays the same size, landscape stretches | One beat of realisation, once per film |
| Crash zoom | Wide to close in a few frames, radial blur between | Comedy, surprise, a detail the character just noticed |
| Worm's-eye / object POV | Lens inside a hole, a mouth, a bag, looking up at a face | The object "sees" the character; fisheye edges help |
| Locked-on | Camera rotates with the subject, the room spins | Dizziness, swagger |
| Fixed cam on an object | Camera attached to a prop while the scene happens around it | Ground-level action, title sequences |
| Projections | A face projected on cloth, a wall, a shirt on a line | Memory or absence without a flashback |
| Collage | Halftone cut-outs on a flat colour (black, white, one red) | Titles, social cuts, anything in the Maghakian palette |
| Shadow box | A small rounded frame floating in black, with UI fragments | Phone-era intimacy; a message as a story beat |
| Match cut | A circle becomes a tunnel becomes a planet | Scene changes that carry meaning |
| Scale-shift transition | A toy car in a hand becomes the real car on a street | Product and children's content |
| Split screen | Two close-ups side by side, lit the same way | Parallel reactions, phone calls |
| Wigglegram | 3-4 lens stereo wobble on a tableau | A group portrait that needs life without a camera move |
| Kinetic typography | Hand-cut title lettering animating over smoke or a plate | Title cards |

## What the clips actually show (added 2026-12-02, pass 2)

46 mixerai.org reference clips and 238 Eyecandy clips were read as four frames each (start, 1/3, 2/3, end). The notes say what changes in the picture, so a prompt can describe the result and not only name the move.

### The test for any move

Compare the first and the last frame. A move is worth its seconds only if the last frame tells something the first did not: a face that was hidden, a room that was not seen, a distance between two people. Write both frames into the prompt. If they would be the same picture, use a static shot.

### Base moves, by what changes

| Move | First frame → last frame | Tell-tale in the picture |
|---|---|---|
| Static | identical | only the actor moves; best in a symmetric or very dark set |
| Pan | subject leaves by one edge, new part of the room arrives | camera stays in place; no parallax between near and far |
| Whip pan | A → blur → B (or back to A) | the middle third is pure streak; it hides a cut |
| Tilt up | shoes → torso or face | verticals converge at the end; camera height does not change |
| Pedestal up | shoes → shorts → chest | verticals stay parallel; camera itself rises |
| Slow zoom in | waist-up → face | background keeps the same perspective, only crops; feels like attention |
| Fast / crash zoom | wide room → eyes, in under a second | slight blur at frame edges; comic or shock |
| Dolly in | figure grows, corridor lines flow outward past the edges | perspective changes; feels like approach |
| Dolly out | subject shrinks, a foreground object enters | the reveal is the new foreground or the emptiness around the subject |
| Truck / side tracking | walker stays the same size and place | background slides and blurs; foreground slides fastest |
| Slider | small sideways move on a seated subject | a mug or record sleeve in the foreground crosses the frame |
| Push past | bars or plants fill the frame, then clear | subject is found, not shown |
| Arc (90–180°) | back of head → profile → face | background swaps completely; the light on the face changes side |
| Orbit (360°) | returns to the first view | subject must be worth seeing from every side: a couple, a car |
| Tracking, leading | subject walks at lens, size constant | people and objects pass between lens and subject |
| Follow, over shoulder | back of head, destination unseen | we learn the place when the subject does |
| Low tracking | feet and ground only | pace and surface tell the mood |
| Chase | distance closes; subject looks back | shake grows toward the end |
| Handheld | framing drifts a few percent | a shoulder or cup edges into frame; breathing, not shaking |
| Snorricam | face locked dead centre | room swings behind; front-mounted shows panic, back-mounted shows where they go |
| Crane up | person at eye level → small under the roof | ends on architecture |
| Crane down | sky or stage → into the crowd | ends on one face |
| Drone push-in | empty land → a vehicle or figure found | horizon stays level |
| Drone pull-back | medium of a person → tiny on a summit | the classic "you are small" ending |
| FPV / first person | hands enter the frame, open a door | wide lens, the body is felt |
| Pass-through | glass, keyhole or mouth fills the frame, then the next space | works as a scene change with no cut |
| Earth zoom-out | plaza → city → coastline | each stage holds a centre point |
| Infinite zoom | eye → iris → galaxy | one object nests the next; needs a clear centre |
| Time-lapse | camera fixed; shadows, clouds, cars jump | lock the tripod or the effect is lost |

### What Eyecandy's examples add

- **Arc as a reveal.** Start behind the subject, end on the face. In ads the same arc sits at table height around food, with the plate centred and the room turning.
- **Arc as a transition.** The camera passes a wall or a pillar during the arc and comes out in another place (night bedroom → daylight field).
- **Dolly in, the Wes Anderson way.** Dead-centre, symmetric set, constant speed, ends on a sign or a face. The opposite way: push through a foreground frame (a wing mirror, an aquarium, a porthole) so the frame itself becomes a vignette.
- **Double dolly (Spike Lee).** Actor and camera ride the same dolly. The actor does not walk, stares into the lens, stays the same size; the street glides behind. Wide lens, slight low angle. Use for a decision or a trance, once per film.
- **Lazy Susan.** Camera in the middle of the table, panning from diner to diner, each one caught mid-reaction. The locked-on version turns the table and the people with the camera so only the walls move.
- **Camera roll.** The horizon turns 90–180° during a move forward. Reads as a world flipping; over a table from above it reads as a clock.
- **Dutch angle.** 15–45°, almost always with a wide lens and a low position. Level the camera again when the scene calms: the return to level is the effect.
- **Split diopter.** A huge face sharp on one side, a small figure sharp far away on the other. The blurred seam hides on a vertical line in the set (a wall edge, a door). Two things the audience must watch at once.
- **Overhead.** Beds, bathtubs, tables, people lying on ice. Square the furniture to the frame; let one arm or object break the symmetry.
- **Bullet time.** Subject frozen mid-action with water, glass or birds hanging in the air, camera arcs a quarter turn. The particles sell it.
- **FPV drone.** One breath through a window, down a façade, along a road behind a car or horses, low over a field. Plan it as three stations: entry, the tight gap, the open ending.
- **Probe lens.** Macro and wide at once, lens at tabletop height: coins, coffee beans, flowers, the inside of a pocket, then the person sharp in the distance. Start inside the object.
- **Speed ramp.** Streaked blur, then a sharp held moment, then streak again. Put the sharp moment on the pose worth a poster.
- **Parallax (2.5D).** A still photograph cut into layers, the layers drifting apart as the camera pushes in. This is how archive photos become cinema; useful for the studio's own history of 48 projects and for documentary inserts.
- **Slit-scan.** Bodies stretch and smear along time. Dance and music video only.
- **Tilt-shift.** High angle, a narrow band in focus, saturated colour: the real town becomes a toy. Fits children's content and maps.

### Writing it for a model

```
Shot starts: <first frame in one sentence>.
<move name>. Movement: <path and what passes the lens>. Speed: <slow, constant / fast, eased>.
Framing: <what stays fixed in frame: subject size, horizon, centre point>.
Shot ends: <last frame in one sentence, with the new information>.
```

Models follow the first and last frame far better than the move name. Name one move per shot. A second move in the same shot (dolly plus roll, arc plus zoom) is where the clip examples break most often: one of the reference "crash zoom out" clips ended in a different location altogether.
