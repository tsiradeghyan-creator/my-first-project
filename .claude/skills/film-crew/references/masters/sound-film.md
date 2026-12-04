# Sound design in feature films: techniques, rules, toolkit

Reference for the Sound department of an AI film crew (short films and reels, 15-180 s; audio lines inside video-generation prompts).

**Read this first: how the file was checked.** The first pass used search-engine excerpts only. On 2026-12-04 an independent fact-check pass opened pages with Firecrawl. Eight pages were read in full: Randy Thom's essay "Designing a Movie for Sound" (on filmsound.org and on A Sound Effect), Walter Murch's Transom text ("Womb Tone" and "Dense Clarity – Clear Density", with his answers to readers), the full text of Michel Chion's "Audio-Vision", the filmsound.org worldizing page, the filmsound.org 1997 glossary, and two Paul Ottosson interviews on The Hurt Locker. Then the Firecrawl daily credit ran out (it resets on 2026-12-05 at 14:16 UTC). No other page was opened and no new search could run.

What this means:
- 12 of the 56 original items are now **[S]**: 1, 2, 3, 4, 5, 6, 22, 34, 45, 46, 51, 54.
- 7 items are **mixed**: the principle is [S] from a read page, the film anecdote is still [S, excerpt]: 9, 23, 27, 29, 31, 32, 38.
- 37 items are still **[S, excerpt]** only. Their quotes come from search excerpts and were not checked.
- 10 new items (57 to 66) were added from the pages read. All are [S].
- Nothing was dropped: no page read contradicted an item outright. Four wordings were wrong and were fixed in place (items 1, 2, 22, 51; see Corrections).
- The refutation pass (a second independent source for each key rule, and a search for disagreement) could only use the eight pages read. Where this file says "confirmed by N", N counts pages read in full, not excerpts.

Status marks: [S] = page read in full and it says this · [S, excerpt] = only a search excerpt was read · [S2] = a secondary page quoting the primary (none used in this pass) · [V] = a known video/page exists, content not read · [K] = own knowledge, unchecked · DROPPED = moved to Corrections (none in this pass).

Already known and not repeated here: Murch's "two and a half" rule, the five-layer ceiling, J-cut and L-cut, silence before a hit.

---

## Top 12 rules, verified

These are the rules with the strongest support from pages read in full on 2026-12-04. "Use" is for a 15-180 s AI-made film or reel.

1. **Decide whose ears we have in every shot** (item 22). Confirmed by 3 independent sources: Ottosson (two separate interviews), Thom ("pov" sequences), Chion (point of audition, null extension). Use: write the listener first; closeness, muffling and level follow from it.
2. **Starve the eye** (items 2, 7). Confirmed by 2 independent sources: Thom, and Murch on "see it = hear it" films. Use: one shot per piece where the image hides the source (dark, back, door, fog) and the sound tells it.
3. **Design the film for sound before the shots are fixed** (items 3, 60). Confirmed by 2 independent sources: Thom's essay, and Ottosson, who was hired before a frame was shot. Use: the Sound department marks "sound leads" shots before the shot list is locked.
4. **Silence is built, and it is a contrast** (items 29, 31, 62). Confirmed by 2 independent sources: Chion and Murch. Rydstrom and Nolan agree in excerpts only. Use: never prompt "silence" alone; name what remains and put noise before it.
5. **Cut hard from loud to quiet** (item 32). Single read source (Murch, Apocalypse Now); Gravity is excerpt only. Use: put the drop on a cut, as the opener or closer of a reel.
6. **Give scene music and voices a real space; keep the background soft-edged** (items 34, 66). Confirmed by 2 pages, both Murch's own words, plus engineer Nick Peck quoted on one of them. Use: write the device and the distance ("small radio, next room"), so speech stays in focus.
7. **The sync point matters more than the real source** (items 5, 65). Single source (Chion, who coined synchresis); Murch's foreword endorses the term. Use: name the frame event each key sound lands on; plan 2-4 hard sync points per piece.
8. **Render the feeling, not the acoustics** (items 4, 6, 61). Single source (Chion). Use: write weight, material and effect on the body, then the sound.
9. **A "wrong" sound on purpose can carry the inner story** (item 27). Single read source for the principle (Murch); the fan and helicopter account is excerpt only. Use: lay the sound of a memory over a similar-looking object.
10. **Keep coded sounds apart** (item 1). Single source (Murch). Use: when a spoken line matters, put only tone, air and music under it; no second voice, no alarm.
11. **Let characters listen, and let one sound change over time** (items 57, 58). Single source (Thom). Use: add one beat where the character stops and hears something; let one sound return changed at the end.
12. **Off-screen sound can hold the real event** (items 36, 46, 59). The principle is confirmed by 2 read sources: Thom ("what should be heard rather than seen") and Chion (acousmatic sound). Burn's "Film 1 and Film 2" wording is excerpt only. Use: calm picture, event beyond the frame, nobody on screen reacts.

Named rules that this pass could not confirm on a page (they stay [S, excerpt]): the phrase "sonic envelope" (A Quiet Place), Burn's "Film 1 and Film 2", Burtt's "organic" quotes, Rydstrom's contrast line, Boyes's story line. Use them as ideas; do not quote them as checked.

Disagreement found in the pages read:
- Dialogue. Chion describes cinema as "vococentric": the voice is nearly always privileged. Thom attacks "wall-to-wall dialog" because it leaves no room for sound. Both hold: keep the story line clear (item 56) and leave beats without speech (item 60).
- Worldizing. Murch says digital reverbs now do the job easily; the rule for prompts is the described space, not the 1973 method.
- The unseen voice. Chion says multitrack cinema has fewer acousmêtres and that the device is on "shakier ground".
- No source read disagreed with point-of-view sound, with contrast, or with starving the eye. That is weak evidence: no search for critics could run.

---

## Techniques

### 1. Principles

**1. Encoded vs embodied sound — Walter Murch**
Sound runs on a spectrum. Speech is "encoded" (it carries a code you must decipher), music is "embodied" (felt directly). Most sound effects fall mid-way; Murch calls them "sound-centaurs", "half language, half music". Some effects work almost like words: his example is a door-knock that says "Someone's here!".
Film: lecture "Dense Clarity – Clear Density" (Transom, 2005); examples from Apocalypse Now, THX 1138, The Godfather.
Use: for each beat choose which end leads. If a line of speech matters, keep the other layers at the embodied end (tone, music), not other "coded" sounds such as a second voice, a phone ring or a siren.
Prompt line: "One clear spoken line; under it only a soft low room tone, no other voices, no alarms."
[S] (Murch's own text, read in full on 2026-12-04) https://transom.org/2005/walter-murch/ · the Designing Sound report was not opened [S, excerpt] https://designingsound.org/2009/10/15/walter-murch-special-womb-tone-and-dense-clarityclear-density/ · Corrected: the earlier "doorbell" example is not in the essay; Murch's example is a door-knock.

**2. Starve the eye — Randy Thom**
If the picture holds back information, the audience starts listening and imagining. Thom's exact sentence: "Starving the eye will inevitably bring the ear, and therefore the imagination, more into play." His section title is "Starving The Eye, The Usefulness Of Ambiguity". He lists ways of "withholding information": darkness, long and short lenses, slow motion, odd angles, black and white.
Film: essay "Designing a Movie for Sound" (Thom says he wrote it in the mid-1990s; the web text is copyright 1999).
Use: plan at least one shot per short where the image hides the source (darkness, a back, a closed door, fog) and the sound tells the story.
Prompt line: "Dark hallway, nothing visible; slow footsteps on wood approach from the left, a key turns."
[S] (Thom's own essay, read in full on two hosts) https://filmsound.org/articles/designing_for_sound.htm · https://www.asoundeffect.com/designing-a-movie-for-sound/ · Corrected: the popular wording "to energize the ear" is not in the essay. The Iris no. 27 print reference was not checked.

**3. Design the shot so sound has room — Randy Thom**
Sound is not something added at the end. Thom's proposal is "to design the film with sound in mind", so that sound can influence the other crafts. He names kinds of shot that help it: extreme long shots, where one can "hear the fullness or emptiness of a vast landscape", very long or very short lenses, slow motion, Dutch angles and moving cameras. He writes that "Most of the great sound sequences in films are 'pov' sequences." He also says audiences read sound with emotion, not intellect, and credits Alan Splet with the line that sound "is a heart thing".
Film: same essay; his later "Notes on Designing Visuals for Sound" (not opened).
Use: the Sound department speaks before the shot list is locked. Ask for one wide, quiet shot and one ambiguous shot; mark them "sound leads".
Prompt line: "Extreme wide desert shot; only wind across sand and one distant engine, very small in the space."
[S] (Thom's own essay, read in full) https://filmsound.org/articles/designing_for_sound.htm · not opened: https://people.willamette.edu/~gorr/classes/ids252/lectures/DesigningSoundRandyThom.pdf · https://randythom.blog/2021/05/01/notes-on-designing-visuals-for-sound/ [S, excerpt]

**4. Added value — Michel Chion**
A sound adds information and feeling to an image in such a way that the audience believes it was already in the picture. Chion's glossary: the value with which a sound enriches an image so that the meaning seems to come "naturally" from the image itself. This is why good sound work looks unnecessary.
Source: "Audio-Vision" (English translation by Claudia Gorbman, 1994).
Use: for every shot ask what the sound should make the picture mean (heavy or light, wet or dry, safe or unsafe) and write that, not just "sound of X".
Prompt line: "The door closes with a heavy, final, vault-like thud."
[S] (Chion's own book, full text read) https://monoskop.org/images/6/6d/Chion_Michel_Audio-Vision.pdf · the course PDF was not opened: https://span2910.commons.gc.cuny.edu/wp-content/blogs.dir/8374/files/2019/08/Chion_Michel_Audio-Vision-edited.pdf

**5. Synchresis — Michel Chion**
When a sound and a visual event happen at the same instant, the mind welds them together, even if the sound is not the "real" one. Chion: "the spontaneous and irresistible weld" between a sound and a visual event that occur at the same time. He adds that the join "results independently of any rational logic". A Star Wars example from the same book (given under added value): with Ben Burtt's door sound over a straight cut from a closed door to an open one, viewers "think they see the door slide open".
Use: this is the licence for every substitute sound in this file. In AI video, a hard sync point (hit, step, door) matters more than a realistic source. Name the frame event the sound must land on.
Prompt line: "A sharp wooden crack exactly on the moment the fist lands."
[S] (Chion's own book, full text read; quote exact) https://monoskop.org/images/6/6d/Chion_Michel_Audio-Vision.pdf · the article was not opened: https://econtact.ca/19_2/basanta_synchresis.html

**6. Rendering, not reproduction — Michel Chion**
Film sound is chosen to convey the feeling of an event, not to copy its real acoustics. The glossary wording: sounds used "to convey the feelings or effects associated with the situation on screen".
Use: describe the effect on the body (weight, speed, pain, cold), then pick the sound. A fall can be a bass drop plus cloth, not the real small thump.
Prompt line: "His fall lands as a deep, heavy body thud with a rush of cloth."
[S] (glossary page read in full; the wording is the site's paraphrase of Chion, not his own sentence. His book has a chapter "The Real and the Rendered", which this pass located but did not read closely) http://filmsound.org/presentation/1997.htm

**7. Do not duplicate the eye with the ear — Robert Bresson**
Bresson's notes: "What is for the eye must not duplicate what is for the ear." And: when a sound can replace an image, cut the image or neutralise it. He calls the ear "profound and inventive"; a locomotive's whistle gives us a whole station.
Source: "Notes on the Cinematograph" (also published as "Notes on the Cinematographer").
Use: in a 15-60 s piece, replace one planned shot with a sound over another image (train whistle instead of a station shot). It saves a generation and deepens the frame.
Prompt line: "Close on her face; off-screen a train whistle and brakes arriving, no train shown."
[S, excerpt] (Bresson's own lines, quoted second-hand; wording differs between translations) https://www.newleftreview.org/issues/ii104/articles/emma-fajgenbaum-an-aphorist-of-the-cinema

**8. Sound and image multiply — Akira Kurosawa**
Kurosawa writes about "the multiplication of sound and image" that he calculated for a scene in Rashomon, and about counterpoint of sound and image instead of plain union.
Source: "Something Like an Autobiography".
Use: test each sound choice with one question: does it only repeat the picture (addition) or does it change it (multiplication)? Keep at least one "multiplying" choice per short.
[S, excerpt] (Kurosawa's own book, via a blog reprint) https://danhowescinephile.blogspot.com/2009/12/critique-conversation-of-blood-how.html · See Corrections for the popular "two or three times" wording.

**9. Organic sources first — Ben Burtt**
Burtt builds unreal things from real recordings. His own words: "The organic nature of the sound is the defining basis for everything done in Star Wars." And on The Phantom Menace: rarely a sound "that doesn't have a real or organic component to it".
Use: describe imaginary sounds (robot, creature, magic, UI) through a real-world source. Models and listeners both accept them more easily.
Prompt line: "The robot's motor sounds like an old hand-cranked generator, worn and slightly uneven."
[S, excerpt] (Burtt's own words in interviews; pages not opened, quotes unverified) https://starwars.com/news/empire-at-40-ben-burtt-interview · https://www.pitt.edu/~kloman/burtt.html · Related [S]: Ottosson says a realistic film has to stay "very, very organic" (https://www.hollywoodreporter.com/news/sound-policy-hurt-locker-20847), and Murch built a field of crickets "layer by layer" from single recorded crickets (https://transom.org/2005/walter-murch/).

**10. If it is not story, it is not in the track — Christopher Boyes**
Boyes, on the discipline of mixing: "it's not part of the story, it doesn't belong in the track."
Film: Avatar films.
Use: the last pass on any sound plan is deletion. For each layer ask what story fact or feeling it carries. If none, cut it.
[S, excerpt] (Boyes's own words; context of the sentence not read) https://www.mixonline.com/?p=137705

**57. Let the characters listen — Randy Thom**
Thom's heading: characters need to have "the opportunity to listen". When a character reacts to a sound, we learn who they are, just as we do when they look at something. He traces the Apocalypse Now mix back to the script, which gave the characters time to listen to the world around them.
Film: essay "Designing a Movie for Sound"; Apocalypse Now as his example.
Use: in any piece over 20 s, give one beat where the character stops, turns the head and hears. It tells the model, and the viewer, that the sound matters.
Prompt line: "She stops and listens; far off, a dog barks twice, then nothing."
[S] (Thom's own essay, read in full) https://filmsound.org/articles/designing_for_sound.htm

**58. A sound that changes over time is worth more than a good sound — Randy Thom**
Thom: a single sound has limited value, but "when a sound changes over time in response to elements in the larger story, its power and richness grow exponentially." His example: a mill's metal shear turns into the click-clack of a train across a time cut.
Use: pick one sound and bring it back changed: nearer, slower, cleaner, or turned into another sound on the cut. In a 30 s film this can be the whole sound arc.
Prompt line: "The steady clank of the factory press slowly becomes the click-clack of train wheels."
[S] (Thom's own essay, read in full) https://filmsound.org/articles/designing_for_sound.htm

**60. Leave room: no wall-to-wall dialogue, no "100% theory" — Randy Thom**
Thom warns that "wall-to-wall dialog" makes it nearly impossible to hear anything else. He also names the "100% theory": each department assumes that making the film work is all its own job, and the result is a logjam of sound and image fighting for attention.
Use: for each shot decide which one department leads (picture, voice, music or effects) and thin the others. Do not let voice-over run under every second of a reel.
[S] (Thom's own essay, read in full) https://filmsound.org/articles/designing_for_sound.htm

### 2. Building a sound from layers

**11. Two plain sources make one new object — Ben Burtt, the lightsaber**
The hum is the idle interlock motor of an old film projector. The buzz is interference picked up from a TV tube by an unshielded microphone. Together they became the "laser sword". Movement was made by waving a microphone past a speaker playing the hum, which gives a natural pitch shift.
Film: Star Wars (1977).
Use: write invented objects as "steady tone + unstable edge", and add a pitch sweep when they move.
Prompt line: "A steady electric hum with a thin buzzing edge; pitch sweeps up and down as the blade swings."
[S, excerpt] (Burtt's account, reported) https://www.wikipedia.com/wiki/Lightsaber · https://theperfectresponse.pages.tcnj.edu/?p=6009

**12. Hit a real thing to get an unreal shot — Ben Burtt, the blaster; animals for a voice**
The laser blast is mainly a hammered guy-wire of a radio tower. Chewbacca is a mix of bears (mostly), walruses, dogs and lions.
Film: Star Wars (1977).
Use: for sci-fi weapons ask for a struck tight metal cable, not a "laser". For creature voices name two or three real animals.
Prompt line: "Each shot is a sharp metallic twang, like a hammer striking a tight steel cable."
[S, excerpt] (reported; sources differ on how he found the wire) https://sites.tufts.edu/starwarssound/?p=11 · https://nofilmschool.com/star-wars-sound-design

**13. A creature voice = one high scream that anchors + one low body — Gary Rydstrom**
The T. rex roar is built on a baby elephant's scream, with a low layer under it (sources name a tiger or an alligator). The footsteps are sonic booms and sections of a falling redwood. Rydstrom's method: "So the first thing I did is record as many animals as I could."
Film: Jurassic Park (1993).
Use: split any big voice into a high "identity" layer and a low "size" layer, and say both.
Prompt line: "A roar: a high trumpeting scream on top of a deep, chest-shaking growl."
[S, excerpt] (Rydstrom's own account on NPR and a Dolby podcast; low layer disputed, see Corrections) https://www.npr.org/2013/04/13/177153801/jurassic-bark-how-sound-design-changed-our-imaginations

**14. Small animals for a small, clever threat — Gary Rydstrom**
The velociraptor voice uses mating tortoises (recorded at Marine World), the breathing of a horse, and an angry goose hiss.
Film: Jurassic Park.
Use: a threat that is close and intelligent gets dry, breathy, short sounds, not a roar.
Prompt line: "Close, dry rasping breaths and a short sharp hiss just behind the wall."
[S, excerpt] (Rydstrom's Vulture interview, reported by others) https://nofilmschool.com/jurassic-park-raptor-noises · https://screenrant.com/jurassic-park-velociraptor-sound-effects-tortoise-sex/

**15. Reject the first, obvious sound; go bigger than life — Gary Rydstrom**
For the liquid-metal T-1000 his first idea was "a goopy mud, liquid sound", which he dropped as too low-tech. He used hard metal instead: the suction of dog food leaving a can for passing through bars, an upturned glass pushed into yogurt for bullet hits, and metal hits of different pitches mixed "until they matched and sounded like one metal hit". Cameron wanted everything bigger than life.
Film: Terminator 2: Judgment Day (1991).
Use: write the texture the story needs (cold, hard, expensive), not the literal material. Short AI films benefit from hyper-real single hits.
Prompt line: "Liquid metal closes with a tight wet suction and a cold metallic ring."
[S, excerpt] (Rydstrom's own words, via Designing Sound and filmsound.org excerpts) https://designingsound.org/2009/07/09/gary-rydstrom-special-terminator-2-judment-day/ · https://www.filmsound.org/t2/

**16. Give a machine a hidden animal — Mark Mangini**
Mangini treated the War Rig as Moby-Dick's white whale, with Immortan Joe as Ahab. Harpoon hits on the tanker are sweetened with humpback whales "moaning and growling"; when the milk sprays out you hear whale blowholes; the slow-motion crash uses whale sounds and slowed bear sounds.
Film: Mad Max: Fury Road (2015).
Use: pick one metaphor for the main object of the short (car = wounded animal, house = sleeping body) and let it colour two or three key sounds only.
Prompt line: "The truck's metal groans like a wounded whale as the harpoon hits."
[S, excerpt] (Mangini's own words in a radio interview) https://laist.com/shows/the-frame/mad-max-sound-designer-mark-mangini-was-inspired-by-moby-dick · https://www.btlnews.com/awards/contenders-sound-editors-mark-mangini-and-scott-hecker-mad-max-fury-road/

**17. "Fake documentary realism" for invented worlds — Mark Mangini and Theo Green**
Everything should sound as if a documentary crew recorded it on location. Green: find ways to record things on Earth "and maybe transform them ever so slightly". Reported numbers: about 3,200 sounds made, only 4 fully electronic. The sandworm's maw began as Mangini half-swallowing a microphone and inhaling hard. Mics were buried in sand; sand movement was recorded in Death Valley. The Voice was not done by electronic processing, which Mangini said would not satisfy.
Film: Dune (2021).
Use: for fantasy and sci-fi shorts write the sound as a field recording: dry, close, slightly imperfect, with air and handling in it.
Prompt line: "Documentary-style natural sound: dry sand hissing and shifting, a deep inhaling rumble rising from below."
[S, excerpt] (makers' own words in press interviews; numbers as reported) https://musicradar.com/news/dune-sound-designer-reveal-how-created-sound-of-sandworms · https://thewrap.com/dune-sound-mark-mangini-giant-worm-magic-voice · https://www.motionpictures.org/2022/03/dune-oscar-nominated-sound-team-on-sandworms-ornithopters-more/

**18. Hide an animal inside a machine to raise fear — Ai-Ling Lee and Mildred Iatrou Morgan**
Inside rocket and capsule sounds the team placed pitch-shifted snake hisses, lion roars, even a stampede that "would burst out of the explosions". Chazelle wanted space travel to feel like a journey to the underworld. Real launches were recorded too (a Falcon Heavy launch is named).
Film: First Man (2018).
Use: when a machine must frighten, ask for one living sound buried in it. Keep it low so it is felt, not recognised.
Prompt line: "Rocket engine roar with a faint animal growl buried inside; metal hull creaks and rattles."
[S, excerpt] (makers' own words; which of the two said which line is unclear) https://laist.com/news/entertainment/first-man-created-space-flight-anxiety-with-lion-and-snake-sounds · https://www.asoundeffect.com/first-man-sound/

**19. Hand-made whooshes; one palette per world — Dane A. Davis**
The bullet-time sound was built by layering organic sources and by swinging cables and ropes to move air. Davis kept two separate palettes: one for the real world, one for inside the Matrix. He notes bullet time is "subjective real time": the world does not slow, Neo's perception changes.
Film: The Matrix (1999).
Use: (a) for slow motion, stretch the air and keep one sound in real time; (b) if a short has two worlds (dream/real, past/now), give each its own small sound palette and never mix them.
Prompt line: "Slow motion: long stretched air whooshes pass the head, each bullet a low humming trail."
[S, excerpt] (Davis's own account in interviews and a podcast transcript, summarised) https://designingsound.org/2009/08/06/dane-a-davis-special-the-matrix-part-1/ · https://tonebenderspodcast.com/188-the-sound-of-matrix-resurrections/2/

**20. A character voice without words — Ben Burtt**
WALL-E's voice is Burtt's own voice taken apart and rebuilt in the Kyma system, with pitch and volume changed. EVE is a Pixar employee's voice treated the same way. The body is found sound: a car being crushed for the compactor, an electric shaver for M-O, a hand-cranked Army generator for slow movement. Burtt says he made 2,600 sound files for the film.
Film: WALL-E (2008).
Use: for a non-speaking character, define voice (pitched vowel-like tones with emotion) and body (one or two real machine sounds) separately.
Prompt line: "The small robot answers with a rising, curious electronic chirp shaped like a spoken word."
[S, excerpt] (Disney fact sheet and Burtt interviews) https://news.disney.com/fun-facts-wall-e-sound · https://news.symbolicsound.com/?p=4035

**21. Kitchen and garage substitutes — Ben Burtt**
Snakes slithering: hands squashing a macaroni-and-cheese casserole. The rolling boulder: a car coasting down a gravel road. The Ark's lid: a toilet-tank lid scraped over stone. Sources add that Burtt rarely uses one noise for one event; he prefers mixes.
Film: Raiders of the Lost Ark (1981).
Use: when the real thing sounds weak, name a household texture in the prompt (wet, gritty, stony).
Prompt line: "Heavy stone lid scrapes open with a gritty ceramic grind."
[S, excerpt] (reports of a Burtt and John Roesch anniversary video) https://nerdist.com/article/how-raiders-of-the-lost-ark-sound-effects-created/ · https://jalopnik.com/a-honda-civic-was-in-raiders-of-the-lost-ark-sort-of-1844210184

### 3. Perspective and subjectivity

**22. Always play the sound from the person you are with — Paul N.J. Ottosson**
Ottosson: "we always played it from the perspective of the person we were with." In a second interview: every cut was "played and mixed of the perspective of the person we were with". He kept it organic, with no "cool" over-the-top effects, because a showy sound would remind you that you are watching a movie. A blast kills by a shock wave of expanding air, so the victim feels it and is dead before the sound arrives. He played the first explosion that way, then returned to real sound as the others heard it. He calls this the hardest part: at every cut, where are we and how does this person perceive it?
Film: The Hurt Locker (2008).
Use: before writing any sound, write whose ears we have in this shot. Distance, muffling and loudness follow from that.
Prompt line: "Heard from inside the helmet: his own breathing close and loud, the street muffled and far."
[S] (Ottosson's own words, both pages read in full; quotes exact) https://www.hollywoodreporter.com/news/sound-policy-hurt-locker-20847 · https://designingsound.org/2010/03/31/the-hurt-locker-exclusive-interview-with-supervising-sound-editorre-recording-mixer-paul-ottosson/ · Removed: an earlier line about "holding back the expected movie explosion" was this file's own gloss, not on either page.

**23. The "sonic envelope" — John Krasinski, Erik Aadahl, Ethan Van der Ryn**
Early on they decided to build a "sonic envelope" for the deaf daughter's point of view. With her cochlear implant on, the audience hears a low hum. Inside that envelope is a second one: complete silence, when she switches it off. A Neumann KU 100 binaural head is named for defining the implant sounds.
Film: A Quiet Place (2018).
Use: give one character a private sound state and cut into it hard, on a close-up. State it as a switch: world sound off, inner sound on.
Prompt line: "Cut to her hearing: all outside sound drops away, leaving a faint low hum and her heartbeat."
[S, excerpt] (makers' own words in press interviews; pages not opened, so the phrase "sonic envelope" is still unverified) https://www.motionpictures.org/2018/04/the-a-quiet-place-sound-design-that-makes-audiences-afraid-of-their-own-noise/ · https://studiodaily.com/2018/04/sound-editors-ethan-van-der-ryn-erik-aadahl-quiet-place-s-seriously-scary-silent-sonic-experience · [S] support for the principle: Chion names the same device "null extension", where the sound world shrinks to what one character hears, and "internal sound" (breathing, heartbeat) https://monoskop.org/images/6/6d/Chion_Michel_Audio-Vision.pdf

**24. Sound from inside the body — Nicolas Becker**
Becker put sensitive mics on Riz Ahmed's body (chest, for breath and pulse-like sounds), on foley artist Heikki Kossi and on himself. He names a DIY stethoscope mic, hydrophones, contact mics, accelerometers and geophones. Mics were also placed inside a mouth and inside skulls and helmets.
Film: Sound of Metal (2019).
Use: for panic, illness, focus or shock, drop the room and describe body sound: breath in the skull, swallowing, blood rush, bone-conducted voice.
Prompt line: "Muffled, underwater-like hearing; his own breathing and swallowing loud inside his head, voices outside dull and distant."
[S, excerpt] (Becker's own words reported by trade press) https://www.mixonline.com/sfp/films-tv/the-resonating-body-in-sound-of-metal · https://www.yahoo.com/entertainment/sound-designer-nicolas-becker-gets-180032832.html

**25. Hear only what the character touches — Glenn Freemantle**
With no air in space, the team "decided to do the sound design from the perspective of touch through vibration, and contact… you hear things from the inside". Cuarón: the only sound heard in space is when a character is, say, using a drill.
Film: Gravity (2013).
Use: a strong rule for vacuum, underwater, thick glass, headphones-on scenes: only sounds conducted through the hands or suit exist, all dull and low.
Prompt line: "No air sound; only dull low thuds and vibrations felt through her gloves and suit, plus breathing."
[S, excerpt] (Freemantle's and Cuarón's own words, reported) https://www.slashfilm.com/958573/gravitys-crew-had-to-get-creative-to-make-sound-work-in-space · https://nofilmschool.com/2013/10/alfonso-cuaron-discusses-approach-to-sound-in-gravity

**26. Subjective hearing loss inside a battle; most of the war is off-screen — Gary Rydstrom**
The Omaha sequence alternates Captain Miller's dulled, shell-shocked hearing with sharp detailed battle sound. Rydstrom: "The vast majority of the sounds in the Saving Private Ryan battles are unseen." Bullet impacts differ by material (sand, water, metal, bodies). He drew on veterans' sound memories; one secondary source says he stressed bullets passing over gunfire for that reason.
Film: Saving Private Ryan (1998).
Use: (a) for chaos, describe what is heard off-screen around the camera, not only what is seen; (b) one sudden drop into dulled hearing gives the viewer a breath and a point of view.
Prompt line: "Sudden muffled ringing silence; distant dull booms; then full battle noise snaps back, bullets zipping past."
[S, excerpt] (the "unseen" quote is Rydstrom's; the rest is analysis and secondary reports) https://usoproject.blogspot.com/2009/11/saving-private-ryan-music-sound.html?m=1 · https://reverseshot.org/symposiums/entry/1230/saving-private-ryan

**27. A wrong sound on purpose shows a state of mind — Walter Murch**
In the opening, Willard looks at a ceiling fan but hears a helicopter. The idea was not in the script; Murch found it while cutting. The first "helicopter" is a synthesised thumping. Murch: "there is no sound of the fan. It's all helicopter sound." Realistic sound enters only as Willard wakes.
Film: Apocalypse Now (1979).
Use: attach the sound of the thing the character cannot forget to a similar-looking object in the present. One such swap can carry a whole backstory in a 30 s film.
Prompt line: "The ceiling fan turns silently; over it, slow heavy helicopter blades thump, dreamlike and far."
[S, excerpt] for the fan and helicopter account (Murch's and Randy Thom's own accounts; pages not opened) https://cinemontage.org/walter-murch-apocalypse-now/ · https://blog.frame.io/2021/07/14/art-of-the-cut-audio-design-skywalker-sound-randy-thom/ · [S] for the principle: Murch writes of sounds that "may be 'wrong' in the literal sense" but work as sonic metaphors, and warns that in most films everything is "see it = hear it" https://transom.org/2005/walter-murch/

**28. A constant inner sound that music covers — Julian Slater**
The film is heard from Baby's point of view: whenever he is not listening to music, the audience hears his tinnitus.
Film: Baby Driver (2017).
Use: a thin constant tone can stand for a character's condition; remove it when they find relief. Good for shorts with headphones, grief or anxiety.
Prompt line: "A thin high ringing in the ears, which stops the instant the music starts."
[S, excerpt] (reported from Slater interviews) https://www.motionpictures.org/2018/02/peek-inside-baby-driver-sound-editing-bay/

### 4. Silence and dynamics

**29. Film "silence" is built, not empty; delay the sound by distance — Richard King and Christopher Nolan**
Nolan says the quiet at the Trinity test is "a very, very complicated set of atmospheres, live recordings of breathing and other sounds". The scene was designed around the real 30 to 40 seconds before the shock wave reached the bunker. King says sound was deliberately delayed from the image as fits the distance. The recurring stomping came largely from production sound; it is hinted early and its source is shown later.
Film: Oppenheimer (2023).
Use: never write "silence" alone. Write what remains (breath, cloth, a far hum). For far events let light come first and sound arrive late. Plant a sound early and reveal its source later.
Prompt line: "Blinding flash in near silence: only breathing and cloth rustle; seconds later a huge rolling shock-wave boom."
[S] for the rule that silence must be built: Chion says the impression of silence "does not simply come from an absence of noise" and needs context and preparation https://monoskop.org/images/6/6d/Chion_Michel_Audio-Vision.pdf · Murch: "You have to invoke the possibility of the sound" https://transom.org/2005/walter-murch/ · [S, excerpt] for the Oppenheimer details (Nolan's and King's own words in interviews; pages not opened) https://www.asoundeffect.com/oppenheimer-film-sound/ · https://www.provideocoalition.com/sound-for-oppenheimer/ · https://ca.news.yahoo.com/boldest-sound-oppenheimer-silence-210000937.html

**30. Subtract until every remaining sound is dangerous — Ethan Van der Ryn and Erik Aadahl**
Van der Ryn: most people think sound work is about how much you add, but here "It was about how much we could take out." Creature vocals were cut back; the clicks are based on animals that echolocate.
Film: A Quiet Place (2018).
Use: in a suspense short, limit the scene to two or three tiny sounds (floorboard, breath, cloth). Any loud sound then becomes a story event.
Prompt line: "Near silence: bare feet on sand, held breath; one wooden creak sounds dangerously loud."
[S, excerpt] (makers' own words) https://www.motionpictures.org/2019/01/oscar-watch-a-quiet-places-sound-designers-on/ · https://qz.com/quartzy/1246604/how-the-sound-designers-of-a-quiet-place-created-primal-terror-out-of-total-silence

**31. Contrast: loud only reads next to quiet — Michel Chion, Walter Murch; Gary Rydstrom as reported**
Chion: silence "is the product of a contrast"; the simplest way to get it is to put a noise-filled sequence before it. Murch, on Apocalypse Now, describes cutting from the helicopters to a quiet schoolyard for the "visceral effect of a sudden transition" from loudness to silence. Reported view of Rydstrom (a blog's paraphrase, page not opened): sound design begins with contrast; to make a sound seem loud, sandwich it between quiet sounds.
Use: mark the loudest moment of the short first, then plan the quiet on both sides of it. In a 15 s reel this is usually one peak only.
Prompt line: "Very quiet room, then one sudden loud gunshot, then a ringing quiet again."
[S] (Chion's and Murch's own words, read in full) https://monoskop.org/images/6/6d/Chion_Michel_Audio-Vision.pdf · https://transom.org/2005/walter-murch/ · [S, excerpt] (a blog's paraphrase of Rydstrom, not his own sentence; not opened) https://wrightonfilm.com/2008/10/22/from-here-on-in-absolute-silence/

**32. Cut from a crescendo to nothing — Gravity; Apocalypse Now**
The film opens with an almost uncomfortably loud crescendo over the titles, then cuts to Earth and sudden silence. Sound drops out on wide shots of space and builds back gradually. Composer Steven Price: the score was to be "psychological and emotional", not descriptive.
Film: Gravity (2013).
Use: a hard cut from peak loudness to near silence is a reliable opener or closer for a reel. Put it on a cut, never on a fade.
Prompt line: "Rising roar builds to a peak and cuts instantly to dead quiet on the wide shot."
[S, excerpt] for Gravity (analysis plus Price's own words; pages not opened) https://en.wikipedia.org/wiki/Gravity_(soundtrack) · https://www.fast-and-wide.com/more/wideangle/7417-case-study-gravity · [S] for the device: Murch calls his cut from the Valkyries attack to a quiet schoolyard "locational silence"; it also puts the audience with the people about to be attacked https://transom.org/2005/walter-murch/

**33. Dialogue as one more sound: a disputed choice — Christopher Nolan, Richard King**
Nolan has defended mixing dialogue under or inside effects, using it like a sound effect to show how loud a place is, and says he aims for clarity of story and emotion through picture and sound together. King calls it a visceral, full-body approach. Critics and audiences complained about unintelligible lines, strongly for Tenet; a mixer told Variety that a mix made in a perfect room can translate very differently in other theatres.
Films: Interstellar (2014), Tenet (2020).
Use: for shorts watched on phones, do the opposite unless the line is truly disposable: words that carry story stay clear. If a line is buried on purpose, the picture must carry its meaning.
[S, excerpt] (Nolan's and King's own statements, reported; the complaints are reported too) https://www.yahoo.com/entertainment/nolan-movies-too-loud-look-221533682.html · https://www.gamesradar.com/tenet-sound-audio-issues-christopher-nolan

**62. Suspension: remove the one sound the picture promises — Michel Chion**
Chion: suspension is when a sound we expect from the scene is suppressed, "either insidiously or suddenly". It leaves a feeling of emptiness or mystery, and viewers often do not notice why. His examples: the spring that stops sounding in The Ballad of Narayama, and the silent snowstorm in Kurosawa's Dreams.
Use: keep the image moving (wind in hair, rain, a crowd) and take its sound away for a few seconds. Cheaper and stranger than full silence.
Prompt line: "Snow whips across the frame but the wind is silent; only his slow breathing is heard."
[S] (Chion's own book, full text read) https://monoskop.org/images/6/6d/Chion_Michel_Audio-Vision.pdf

### 5. Ambience and space

**34. Worldizing — Walter Murch**
Play a finished recording through a speaker in a real place and record it again, so it takes on that place's acoustics. For American Graffiti Murch and Lucas played the radio show from one Nagra in a suburban backyard and recorded it on a second Nagra "fifty-or-so-feet away", moving the microphone while Lucas moved the speaker through 180 degrees. They did it twice. In the mix Murch blended the dry studio track with the two worldized tracks: the dry track gives power, the worldized tracks give atmosphere. He says he developed the idea in the late 1960s, and later found that Welles had done a simpler, static version for Touch of Evil. Lucasfilm says nearly every scene used it (page not opened).
Limit, in Murch's own words: digital reverb units now do this "very easily in the studio"; he still values the hand-made version for its random "truth".
Film: American Graffiti (1973); also THX 1138 and Apocalypse Now by reputation [K].
Use: any music or voice that lives inside the scene must be described with its place and device: small speaker, next room, across a car park, drifting in and out.
Prompt line: "Old rock-and-roll from a car radio across the parking lot, thin, echoing off buildings, drifting with the wind."
[S] (two pages read in full: the filmsound.org definition, which quotes Murch's interview, and Murch's own Transom text) https://filmsound.org/terminology/worldizing.htm · https://transom.org/2005/walter-murch/ · not opened: https://www.lucasfilm.com/news/walter-murch-american-graffiti/ [S, excerpt]

**35. Room tone as the world itself — Alan Splet and David Lynch**
Lynch describes the Eraserhead sound not as music but as tones: "room tones, tones of an industrial city". The pair listened to stock effects, then chose to record everything from scratch and re-pitch and re-edit it, close to musique concrète. They worked on the sound for many months.
Film: Eraserhead (1977).
Use: give every location one named, pitched tone (radiator hiss, far factory hum, fridge drone). Changing or removing that tone is a story move.
Prompt line: "Constant low industrial drone and radiator hiss fill the small room; no music."
[S, excerpt] (Lynch's own description plus journalism; pages not opened) https://www.dazeddigital.com/music/article/35200/1/eraserhead-soundtrack-40th-anniversary · https://en.wikipedia.org/wiki/Alan_Splet · Small [S] support: Murch cites the dense background sounds of Eraserhead as effects that act like music https://transom.org/2005/walter-murch/

**36. "Film 1 and Film 2": the film you see and the film you hear — Johnnie Burn and Jonathan Glazer**
Burn: "We described it as Film 1 and Film 2, the film you see and the film you hear." The picture is a family drama; the sound, all off-screen, is the camp next door. He spent about a year and a half recording on location, wanted it to "feel like a found document", and the set had about 20 hidden microphones. A press headline mentions a 600-page research document.
Film: The Zone of Interest (2023).
Use: the strongest tool for a short with a limited image budget. Keep the picture calm and ordinary; put the real event in off-screen sound that no one on screen reacts to.
Prompt line: "Quiet sunny garden; beyond the wall, faint distant shouting, dogs, machinery and a low furnace roar."
[S, excerpt] (Burn's own words in interviews; pages not opened on 2026-12-04, so the "Film 1 and Film 2" quote is still unverified; the 600-page figure is a headline only) https://filmmakermagazine.com/?p=123965 · https://www.frieze.com/article/crafting-sound-the-zone-of-interest · https://www.motionpictures.org/2024/01/the-zone-of-interest-sound-designer-johnnie-burn-on-creating-the-soundscape-from-hell/

**37. Immersion is credibility, not volume — Johnnie Burn**
Burn: immersive sound "isn't big wooshing noises and using all the speakers in the room and being very loud, it's about credibility and authenticity."
Films: Under the Skin (2013), The Zone of Interest.
Use: for realistic shorts ask for plain, slightly rough location sound; ban whooshes, risers and impacts unless the genre needs them.
Prompt line: "Plain natural street sound as recorded: traffic, wind on the microphone, passing voices; no music, no effects."
[S, excerpt] (Burn's own words) https://www.sleek-mag.com/article/johnnie-burn-you-can-close-your-eyes-but-you-cant-close-your-ears/

**38. A few amplified natural sounds in place of music — Sergio Leone**
Morricone had written music for the long station opening. Leone judged it wrong and dropped it for amplified natural sounds: a squeaking windmill, a telegraph, dripping water, a fly. Designer Carlo Simi recalled Leone exploding when someone tried to oil the windmill before it was recorded. Morricone reportedly called this one of the best things Leone did in the film.
Film: Once Upon a Time in the West (1968).
Use: for waiting and tension, choose three or four small repeating sounds, each with its own rhythm, each louder than life. No score.
Prompt line: "Hot empty station: a rusty windmill squeaks in rhythm, water drips on a hat, a fly buzzes."
[S, excerpt] for the Morricone and Simi stories (film history sources; pages not opened) https://scrapsfromtheloft.com/movies/ennio-morricone-scoring-once-upon-a-time-in-the-west/ · https://www.tcm.com/articles/12473/once-upon-a-time-in-the-west · [S] that the opening runs without music on a few sparse sounds: Chion writes that Leone "made do with the occasional creaking of a weather vane or a noria" (analysis, not Leone's words) https://monoskop.org/images/6/6d/Chion_Michel_Audio-Vision.pdf

**39. Place music in the space; let distance set the level — Alfred Hitchcock**
Almost all sound in the film comes from inside its world. Music drifts across the courtyard; it is made thinner and tinnier as though it came from across the yard, and its source is later shown. Sounds get louder or softer with distance.
Film: Rear Window (1954).
Use: for a one-location short, let all music come from neighbours, radios or a street player, and change its tone and level with camera distance.
Prompt line: "A piano practising in a far apartment, thin and distant across the courtyard, with faint city noise."
[S, excerpt] (analysis, not Hitchcock's words) https://the-take.com/read/in-rear-window-what-is-unique-about-the-use-of-sound-and-music · https://en.wikipedia.org/wiki/Rear_Window

**40. Sound in place of score — Andrei Tarkovsky and Eduard Artemyev**
Tarkovsky pushed Artemyev to make sound worlds instead of conventional music, closer to how sounds occur in reality. For Solaris Artemyev used drones from the ANS synthesizer and recreated the sounds of a Brueghel painting (faint voices, bells, birds). Stalker (Synthi 100) blends natural sounds, railway noise and processed material. After Solaris Tarkovsky made no film with a regular music track.
Films: Solaris (1972), Stalker (1979).
Use: for poetic shorts, let one real sound (rail wheels, water, wind in grass) slowly turn into a tone, and call that the score.
Prompt line: "Steady rail-wheel clatter slowly blends into a soft electronic drone; water drips, far birds."
[S, excerpt] (academic and critical analysis; Tarkovsky's book only paraphrased) https://eefb.org/retrospectives/eduard-artemyevs-compositional-strategies/?pdf=7883 · https://mubi.com/en/notebook/posts/notebook-soundtrack-mix-7-poetic-refrain-the-music-and-sounds-of-tarkovsky

**41. Minimalism: one tiny sound carries the scene — Skip Lievsay and the Coens**
Lievsay called No Country for Old Men "a very good collaboration in minimalism", the opposite of the Star Wars or Transformers style. Critics single out small real details such as the crinkle of a gum wrapper. The film does have a score, a very quiet one (see Corrections).
Film: No Country for Old Men (2007).
Use: in a tense dialogue or stand-off, pick one small close sound and give it the foreground.
Prompt line: "Silent shop; a candy wrapper slowly uncrinkles on the counter, close and crisp."
[S, excerpt] (Lievsay's own phrase plus critics' analysis) https://designingsound.org/2007/11/no-country-for-old-men-exclusive-interview-with-sound-designerre-r · https://nofilmschool.com/no-country-sound

**59. Show the source once, then let the sound carry the place; play far against near — Randy Thom**
Thom: feature a sound over one shot of its source, and then "we never have to see it again"; each time it returns, even low under dialogue, the audience knows what and where it is. He adds that the contrast between a sound heard far away and the same sound close up "can be a very powerful element".
Use: spend one early shot on the machine, bell or sea. After that, use its sound alone to say "we are still here" or "we are getting closer".
Prompt line: "The mill's heavy rhythmic pounding, heard faintly from several streets away."
[S] (Thom's own essay, read in full) https://filmsound.org/articles/designing_for_sound.htm

**64. Two kinds of ambience: the ground and the small touches — Michel Chion**
"Territory sounds" are continuous and are the place itself (birdsong, surf, church bells). "Elements of auditory setting" are short sounds from a point source that come and go: Chion's examples are a far dog bark, a phone ringing next door, a police siren.
Use: for each location write one territory sound and two or three intermittent touches. The touches make a generated ambience feel inhabited.
Prompt line: "Steady evening crickets; now and then a distant dog barks and a phone rings next door."
[S] (Chion's own book, full text read) https://monoskop.org/images/6/6d/Chion_Michel_Audio-Vision.pdf

**66. Sonic depth of field — Walter Murch**
Murch gives the reason for worldizing: it is "the acoustic equivalent of depth of field in photography". Background music that is diffuse has no sharp edges for the ear to catch, so the voice in front stays in focus. Music that is only turned down keeps its edges and fights the dialogue.
Use: when music or a crowd sits behind speech, ask for it to be distant, echoing and soft-edged, not just quiet.
Prompt line: "Her voice close and dry; the party music behind is blurred and echoing, as if through two rooms."
[S] (Murch's own words on two pages read in full) https://transom.org/2005/walter-murch/ · https://filmsound.org/terminology/worldizing.htm

### 6. Foley and bodies

**42. Foley is a performance to picture — Jack Foley**
Foley and his colleagues "walked" an actor's performance in sync with the picture to supply missing footsteps. With a cane he could make the footsteps of two or three people. The craft began when Universal had to add sound to the already finished Show Boat (1929). His last film was Spartacus, where he did a leg-chain sequence with footsteps and key chains.
Use: write footsteps and cloth as acting: weight, pace, surface, mood of the walker. Two adjectives are enough.
Prompt line: "Slow, tired leather-soled footsteps on wet cobblestones, with a walking stick tapping every second step."
[S, excerpt] (history pages) https://www.filmsound.org/foley/jackfoley.htm · https://en.wikipedia.org/wiki/Jack_Foley_(sound_effects_artist)

**43. Props for flesh, bone and horror — Gary Hecker and general foley practice**
Hecker layers a wet chamois with his own voice for gore, bones cracking and blood, and keeps a "really cool, creaky chair" for stairs and floorboards. A general foley trick named by a trade article: snapping celery for breaking bones. On a film he and his partner go reel by reel adding footsteps, props and ambient sounds.
Use: describe body sounds by texture (wet, fibrous, dry snap) and keep them short and close.
Prompt line: "A wet tearing squelch followed by one dry, fibrous snap, very close."
[S, excerpt] (Hecker's own words via Mental Floss; the celery line is general practice, not Hecker) https://www.mentalfloss.com/entertainment/movies/how-foley-artists-make-horror-movie-sound-effects · https://www.techradar.com/news/video/foley-the-art-of-movie-sound-effects-1301281

**44. Post-synchronised comic sound — Jacques Tati**
Tati added sound after the shoot. Dialogue is mixed low, "largely subordinated to the role of a sound effect", so the viewer watches behaviour. Every gesture gets a clipped, exact sync effect, and characters are defined by a sound: Hulot's sister by the loud clack of her heels.
Films: Mon Oncle (1958), Playtime (1967).
Use: for comedy and brand films without dialogue: mumbled voices as texture, one signature sound per character, each gag closed by a short dry effect.
Prompt line: "Indistinct mumbled chatter; her high heels clack sharply on tile; a rubbery door thunk punctuates the gag."
[S, excerpt] (analysis and encyclopedia summaries) https://philipbrophy.com/projects/mediaarts/modernsoundtrack1/03.html · https://wikipedia.com/wiki/Mon_oncle

**61. Materializing sound indices: how much "matter" a sound carries — Michel Chion**
These are the details in a sound that make us feel what it is made of and how it is produced: wood, metal, paper or cloth; friction, impact, uneven movement. Many of them pull a scene "toward the material and concrete"; few of them make characters and story feel "ethereal, abstract and fluid".
Use: a dial for the Sound department. Gritty realism: ask for scrape, breath, cloth, grit, small flaws. Dream, luxury, memory: ask for clean, smooth sounds with those details removed.
Prompt line: "Every footstep has grit and a slight leather creak; the chair scrapes roughly on stone."
[S] (Chion's own book, full text read) https://monoskop.org/images/6/6d/Chion_Michel_Audio-Vision.pdf

### 7. Sound against or with picture

**45. Anempathetic sound — Michel Chion**
Sound, usually music inside the scene, that shows "conspicuous indifference" to what is happening, which makes the moment more tragic. Chion's example: a radio keeps playing a happy tune after the person who switched it on has died. The opposite, empathetic sound, matches the mood.
Use: for a death, break-up or shock, keep a cheerful source running (radio, toy, ringtone) and do not let it react.
Prompt line: "A cheerful pop song keeps playing from a small kitchen radio over the still, silent room."
[S] (Chion's own book, full text read; the definition and the radio example are in his glossary. He notes the effect intensifies emotion and does not freeze it) https://monoskop.org/images/6/6d/Chion_Michel_Audio-Vision.pdf · http://filmsound.org/presentation/1997.htm · not opened: https://en.wikipedia.org/wiki/Anempathetic_sound

**46. The acousmêtre: a voice with no body — Michel Chion**
Acousmatic sound is heard without its cause being seen. An acousmêtre is, in the glossary's words, a kind of invisible voice-character with mysterious powers. The power lasts while the source stays unseen; showing the body ("de-acousmatizing", Chion's word for Lang's M) ends it. Murch's foreword to the book gives the usual examples: the wizard in The Wizard of Oz, Hal in 2001 and the mother in Psycho. Limit: Chion himself says multitrack sound puts the acousmêtre "on shakier ground" and that recent cinema has fewer of them.
Use: keep a threatening or all-knowing speaker off-screen for the whole short, or reveal them only in the last shot.
Prompt line: "A calm male voice speaks from somewhere unseen in the room, close and dry; nobody is visible."
[S] (glossary page and Chion's book, both read in full) http://filmsound.org/presentation/1997.htm · https://monoskop.org/images/6/6d/Chion_Michel_Audio-Vision.pdf · not opened: https://en.wikipedia.org/wiki/Acousmatic_sound

**47. No score: designed sound and the quiet between — Alfred Hitchcock, Oskar Sala, Remi Gassmann**
The Birds has no conventional score. Bird cries and wing-beats were produced electronically, mostly on Sala's Mixtur-Trautonium, with Gassmann. Bernard Herrmann is credited as sound consultant. Critics stress the screeches and "the eerie quiet in between".
Film: The Birds (1963).
Use: for horror and unease, replace music with one slightly unnatural version of a natural sound, and leave gaps.
Prompt line: "No music. Harsh, slightly electronic bird shrieks and wing-beats swell, then stop dead."
[S, excerpt] (film history and scholarship; Herrmann's real role is disputed, see Corrections) https://the.hitchcock.zone/wiki/Oskar_Sala · https://core.ac.uk/download/212687589.pdf

**63. Uneven sound brings a still image to life — Michel Chion (temporalization)**
Sound changes how time is felt in a picture. Chion: a smooth, continuous sound is "less 'animating'" than an uneven or fluttering one. An irregular sound, such as dripping water, keeps the ear on alert. What counts is regularity, more than musical tempo.
Use: AI shots are often static or slow. Put a slightly irregular sound under them (drips, a flickering tube, uneven wind) to add tension and time. Use a smooth drone when the image should feel frozen.
Prompt line: "Still room; water drips at uneven intervals, a fluorescent tube flickers and buzzes."
[S] (Chion's own book, full text read) https://monoskop.org/images/6/6d/Chion_Michel_Audio-Vision.pdf

**65. Plan the sync points like accents in music — Michel Chion**
A sync point is a salient moment where a sound event and a visual event meet. Chion compares it to "an accented chord in music". The punch is his emblem: in life it may be silent, on screen the impact sound is close to obligatory.
Use: mark two to four sync points in a short (a hit, a door, a cut, a title) and give each a clear sound. Let the rest of the track float more loosely.
Prompt line: "Exactly on the cut to black, one heavy door slam."
[S] (Chion's own book, full text read) https://monoskop.org/images/6/6d/Chion_Michel_Audio-Vision.pdf

### 8. Music and effects together

**48. Effects cut in bars and beats, pitched to the song — Julian Slater**
Slater: "we worked in bars and beats." Each track was broken down to its tempo; gunshots were replaced to sound more musical, with off-screen ricochets added to play with the music. Gunshots, wipers and even a car-door chime sit in sync with the track. Edgar Wright says the sync was built into the choreography on set, not only in the edit.
Film: Baby Driver (2017).
Use: for music-led reels, fix the track first, list its BPM and key, and place 3-6 diegetic sounds on beats. Ask for effects tuned to the track.
Prompt line: "Gunshots, door slams and wipers land exactly on the song's beat, like extra percussion."
[S, excerpt] (Slater's and Wright's own words) https://www.waves.com/mixing-baby-driver-julian-slater · https://studiodaily.com/2018/01/oscar-nominated-sound-mixer-editor-designer-julian-slater-making-baby-driver-move-beat

**49. One real sound becomes the pulse; an endless rise; engines in tempo — Nolan, Hans Zimmer, Richard King**
Nolan recorded his own insistently ticking watch and sent it to Zimmer, who made it the pulse of the score. The script was written to fit a Shepard tone, the illusion of a pitch that seems to rise for ever (stacked sine waves an octave apart). One account says boats and motors were set in the same tempo as the music. King says sound can orchestrate emotion the way music does.
Film: Dunkirk (2017).
Use: take one sound from the story (clock, heartbeat, indicator click, dripping tap) and make it the metronome for the cut and the music. For rising tension ask for a tone that keeps climbing.
Prompt line: "A fast watch tick runs under everything; a tense tone keeps rising and never resolves."
[S, excerpt] (encyclopedia and press reports of the makers' accounts) https://en.wikipedia.com/wiki/Dunkirk_(soundtrack) · https://www.sfcv.org/article/inside-the-making-of-dunkirks-landmark-soundtrack

**50. Music before the shoot — Sergio Leone and Ennio Morricone**
Most of Morricone's music for the film was recorded before production so that Leone could play it on set during filming, to set mood and pace for the actors.
Film: Once Upon a Time in the West (1968).
Use: choose or generate the track before the video generations. Time shot lengths, moves and cuts to it, then decide where it is dropped for natural sound (see 38).
[S, excerpt] (film history sources) https://www.tcm.com/articles/12473/once-upon-a-time-in-the-west · https://www.Wikipedia.com/wiki/Once_Upon_a_Time_in_the_West

**51. Play every scene as if there will be no music — Paul N.J. Ottosson**
Bigelow told Ottosson at their first meeting that she did not intend to have music beyond the credit roll, so it would be up to him "to design the entire thing". He built pacing with placed background sounds "to do what music otherwise would have done". The finished film does have a sparse score (Beltrami and Sanders); Ottosson says it feels powerful because so little music came before it.
Use: write the sound plan so the short works with the music muted. Music is then a choice, not a patch.
[S] (Ottosson's own words, both pages read in full) https://designingsound.org/2010/03/31/the-hurt-locker-exclusive-interview-with-supervising-sound-editorre-recording-mixer-paul-ottosson/ · https://www.hollywoodreporter.com/news/sound-policy-hurt-locker-20847 · Corrected: the earlier wording, that the team "did not know which scenes would get music", is not on either page.

**52. Period patina: sound and music as one texture — Ren Klyce and David Fincher**
For Mank, Klyce booked an empty cinema to make the track "sound old", and Fincher wanted a hissing, crackling track for the period. Klyce says sound and music can co-exist as one texture, and admits deliberately muddying audio frightened him.
Film: Mank (2020).
Use: for period or archive-look shorts, name the carrier: old optical film sound, narrow band, hiss, slight theatre echo. Apply it to voice, music and effects together.
Prompt line: "1940s film sound: narrow mono, soft hiss and crackle, voices slightly boxy with old-theatre echo."
[S, excerpt] (Klyce's own words in press interviews) https://www.thewrap.com/why-mank-sound-designer-booked-an-empty-movie-theater-to-make-the-film-sound-old-exclusive-video/ · https://www.hollywoodreporter.com/behind-screen/how-mank-and-soul-sound-designer-returned-to-old-hollywood-and-then-visited-the-afterlife

### 9. Working method

**53. Record your own library first; libraries do not hold new objects — Rydstrom, Mangini**
Rydstrom began Jurassic Park by recording as many animals as he could. Mangini: a worm, a shield or an ornithopter cannot be found in a sound library, so the designers must create them. Burn recorded for a year and a half; the Dune team worked about 18 months.
Use: for a series or brand world, generate and save a small house library early (5-10 signature sounds) and reuse it across episodes for continuity.
[S, excerpt] (makers' own words) https://www.npr.org/2013/04/13/177153801/jurassic-bark-how-sound-design-changed-our-imaginations · https://www.motionpictures.org/2022/03/dune-oscar-nominated-sound-team-on-sandworms-ornithopters-more/

**54. Three ways of listening — Michel Chion, taken up by David Sonnenschein**
Causal listening asks what made the sound. Semantic listening reads its code (speech, alarms). Reduced listening hears the sound itself: volume, pitch, timbre. Sonnenschein uses these in his teaching and built his "Sound Spheres" model on them.
Use: write each prompt sound in two parts: the cause (what) and the reduced qualities (pitch, length, texture, loudness). Models often miss the second part unless it is written.
Prompt line: "A door buzzer: harsh, low-pitched, two short bursts, slightly distorted."
[S] for Chion's three modes (his own book, chapter "The Three Listening Modes", read) https://monoskop.org/images/6/6d/Chion_Michel_Audio-Vision.pdf · [S, excerpt] for Sonnenschein (page not opened) https://designingsound.org/2011/05/10/david-sonnenschein-special-sound-spheres/ · Sonnenschein's book steps were not found.

**55. Objects and beds — Dolby Atmos**
In Atmos a "bed" is channel-based, like wider surround with height. An "object" is a single sound that can be placed and moved freely; the cinema processor decides which speakers play it. Dolby keeps both: beds for wide textures, objects for point sounds.
Use: plan in two groups even for stereo: beds (room tone, weather, crowd) that never move, and two or three objects (a fly, a car pass, a voice) with a stated position and path.
Prompt line: "Steady rain all around; one motorbike passes from left to right, close."
[S, excerpt] (Dolby's own documents and Sound On Sound) https://professional.dolby.com/siteassets/content-creation/dolby-atmos/why-dolby-atmos-white-paper.pdf · https://www.soundonsound.com/techniques/mixing-atmos-andy-bradfield

**56. Mix for where it will be heard; dialogue leads — delivery practice**
Netflix's specification separates a theatrical mix at an 85 dB reference from a near-field (home) mix at 79 or 82 dB SPL, and asks for separate deliverables. A crew guide states the hierarchy as "Dialogue is king"; Berklee describes the mixer deciding when dialogue rules and when a story-relevant effect must rise above it.
Use: reels are heard on phone speakers: little bass, small dynamic range. Keep speech on top, keep peaks modest, and do not rely on sub-bass for meaning (see the infrasound note).
[S, excerpt] (specification and career-guide pages, not a named mixer) https://backlothelp.netflix.com/hc/en-us/articles/360001794307-Netflix-Sound-Mix-Specifications-Best-Practices-v1-5 · https://www.berklee.edu/careers/roles/re-recording-mixer-film-video

---

## Toolkit named by the makers

Only gear and software that a source excerpt names. The Nagra row was checked on the full filmsound.org page on 2026-12-04 and is [S]. One tool was added from a page read: Ottosson says he used "a lot of band compressing" and "MacDSP plug-ins" (his spelling; probably McDSP) on The Hurt Locker [S]. Nothing else here was checked on the maker's full page.

| Tool | Who / where | Mark and source |
|---|---|---|
| Kyma (Symbolic Sound) | Ben Burtt, WALL-E's voice; a 2024 interview with Burtt on the maker's site | [S, excerpt] https://news.symbolicsound.com/?p=4035 · https://news.disney.com/fun-facts-wall-e-sound |
| Two Nagra tape recorders, a speaker and a moving microphone | Murch and Lucas, worldizing for American Graffiti | [S] https://filmsound.org/terminology/worldizing.htm |
| Mixtur-Trautonium | Oskar Sala, bird sounds for The Birds | [S, excerpt] https://the.hitchcock.zone/wiki/Oskar_Sala |
| ANS synthesizer; EMS Synthi 100 | Eduard Artemyev, Solaris; Stalker | [S, excerpt] https://en.wikipedia.org/wiki/Eduard_Artemyev |
| Neumann KU 100 binaural head | A Quiet Place, the cochlear-implant sounds | [S, excerpt] https://studiodaily.com/2018/04/sound-editors-ethan-van-der-ryn-erik-aadahl-quiet-place-s-seriously-scary-silent-sonic-experience |
| Contact mics, hydrophones, geophones, accelerometers (a Brüel & Kjær three-axis accelerometer), a DIY stethoscope mic | Nicolas Becker, Sound of Metal | [S, excerpt] https://www.mixonline.com/sfp/films-tv/the-resonating-body-in-sound-of-metal |
| About 20 hidden directional microphones on set | Johnnie Burn, The Zone of Interest | [S, excerpt] https://filmmakermagazine.com/?p=123965 |
| Microphones buried in sand | Theo Green, Dune | [S, excerpt] https://musicradar.com/news/dune-sound-designer-reveal-how-created-sound-of-sandworms |
| Pro Tools | Dane Davis, The Matrix (he says it was not yet powerful or stable in 1998) | [S, excerpt] https://www.asoundeffect.com/matrix-resurrections-sound/ |
| Microphone waved past a loudspeaker (manual Doppler) | Ben Burtt, lightsaber movement | [S, excerpt] https://theperfectresponse.pages.tcnj.edu/?p=6009 |
| Soundminer (library database, can host plug-ins) | named in general sound-designer interviews, not by the people above | [S, excerpt] https://www.musicradar.com/news/so-you-want-to-be-a-sound-designer-from-league-of-legends-to-final-fantasy-here-are-dylan-levitts-career-tips |
| Sound Devices 702T recorder | Jamie Hardt (supervising sound editor) field kit | [S, excerpt] https://www.asoundeffect.com/jamie-hardt-field-recording-immersive-audio/ |
| Sennheiser MKH 416 shotgun (called the industry standard by its maker) | manufacturer page; a TV sound designer also names the MKH 8018 and Zoom F3 | [S, excerpt] https://www.sennheiser.com/en-be/stories/the-pulse/the-pulse-stories/50-years-of-the-sennheiser-mkh-416-the-legendary-mic-celebrates-its-golden-anniversary |
| Rycote wind protection | field recordist Paul Virostek | [S, excerpt] https://rycote.com/newsroom/the-art-of-field-recording/ |

Not found named by any source in this pass: iZotope RX (one article about Sound of Metal names an "Ircram Lab" tool, probably IRCAM software; unclear), Altiverb, Envy, Dehumaniser, Sound Particles, Soundly, Pro Sound Effects, Boom Library, Kyma on Dune, and the field kits of Richard King, Erik Aadahl or Ben Burtt. They may well be used; no source was read that says so. Leave them out of rules until checked.

---

## Corrections and myths

Fixed on 2026-12-04 after reading the pages:
- **"Starve the eye to energize the ear" (item 2).** Not Thom's wording in the essay as read on two hosts. His sentence is: "Starving the eye will inevitably bring the ear, and therefore the imagination, more into play." Use that.
- **Murch's "doorbell" (item 1).** Not in the Transom text. His example of an effect that works like a word is a door-knock, and footsteps that say "Step! Step! Step!".
- **The Hurt Locker and music (item 51).** The earlier claim, that the team did not know which scenes would get music, is on neither interview page. Ottosson says Bigelow planned no music beyond the credits when they met; the released film has a sparse score.
- **The Hurt Locker "holds back the movie explosion" (item 22).** This was the file's own gloss. What Ottosson says: the victim never hears the blast, so he played the shock wave first and the real explosion after.
- **Worldizing "invented by Murch" (item 34).** filmsound.org calls it a concept created by Murch. Murch himself says he developed it in the late 1960s and later learned that Welles had re-recorded music through an alley for Touch of Evil. Say "named and developed by Murch".
- **"Sound is a heart thing".** Thom credits this line to Alan Splet. Do not give it to Thom.
- **Who invented "sound design".** Thom's essay credits the term to both Ben Burtt and Walter Murch. See also the Murch note below.

Earlier notes (from excerpts, not re-checked):
- **Blaster and the Golden Gate Bridge.** A common story says the blaster came from Golden Gate Bridge cables. The Tufts page says no: it is a hammered wire on a radio tower. Stories of how Burtt found it differ (a search around Los Angeles, or a backpack catching a wire on a hike). https://sites.tufts.edu/starwarssound/?p=11
- **T. rex roar recipe.** All sources agree on the baby elephant. The low layer is given as a tiger in one source and an alligator in another; one lists all three. Do not state one fixed recipe. The "male dolphin" raptor layer rests on a single secondary source.
- **Dune sandworm "swallowed microphone".** Headlines say swallowed. The fuller accounts say Mangini half-swallowed a mic or put it in his mouth and inhaled. The "Rice Krispies on sand" story was found only on a student blog: unverified. No source found for a hydrophone in sand or for Kyma on Dune.
- **Oppenheimer's silence** is not digital silence. Nolan describes it as a complex bed of atmospheres and breathing.
- **A Quiet Place "silence".** The film has near-silence and a low hum for the implant; "complete silence" is used only inside the daughter's envelope when the implant is off. Whether that is true digital zero was not confirmed.
- **Irréversible and infrasound.** Noé himself said: "We added 27 Hz of infrasound… You can't hear it, but it makes you shake." Problems: 27 Hz is very low bass, not infrasound in the strict sense (below about 20 Hz) [K]; one source says the tone runs for the first sixty minutes, the popular "first thirty minutes" comes from a fan-style page; the nausea claim is anecdote from Cannes reports, and weapons researcher Jürgen Altmann is cited as saying there is no reliable evidence that infrasound causes nausea and vomiting. Rule: low-frequency dread is a real, audible bass effect in cinemas; do not promise physical effects, and remember phones cannot play it. https://www.cambridge.org/core/books/resonant-bodies-in-contemporary-european-art-cinema/sonic-subjection-gaspar-noes-irreversible-and-the-dystopian-limits-of-the-resonant-body/AC3AEC08F2845D446E38EB7B539DD052
- **"Films are 50 percent visual and 50 percent sound" (Lynch).** Widely quoted, no primary source found. Documented nearby lines: "Sound is fifty percent of a film, at least" (2008 interview) and "cinema is sound and picture moving together in time" (BFI). Quote those instead. https://www.bfi.org.uk/sight-and-sound/interviews/david-lynch-music-sound-chrystabell-cellophane-memories
- **Kurosawa "multiplies two or three times".** The exact popular wording was not found. What was found is his phrase "the multiplication of sound and image" in the autobiography. Use that.
- **Bresson's wording.** Aphorisms differ by translation. Found: "The eye (in general) superficial, the ear profound and inventive" and "What is for the eye must not duplicate what is for the ear." The line about a sound never coming to "the rescue" of an image appeared only in a broken scan; do not quote it verbatim until checked against the book.
- **Murch and "sound designer".** Confirmed: he received the first "Sound Designer" credit, for Apocalypse Now. That he coined the term is "widely attributed" (Wikipedia), which is weaker. Apocalypse Now is also credited with establishing the 5.1 layout.
- **The Wilhelm scream.** First recorded for Distant Drums (1951); it got its name from Private Wilhelm in The Charge at Feather River (1953); Ben Burtt named and revived it. The performer is not proven: Sheb Wooley is the most likely candidate, from a call sheet Burtt found and from his widow's statement. Lesson for prompts: a famous stock sound is recognised as a joke; do not use one where the moment is serious. https://en.wikipedia.org/wiki/Wilhelm_scream
- **The Birds and Bernard Herrmann.** He is credited as sound consultant, but scholar James Wierzbicki finds no document that shows what he actually did; Herrmann himself said "It wasn't music at all."
- **No Country for Old Men "has no score".** False. Carter Burwell wrote a very quiet score; a Dolby podcast with Burwell and Lievsay says so directly.
- **Saving Private Ryan "no music at Omaha Beach", the "seashell" shell-shock effect, and "bullets over guns because veterans said so".** All three appeared only in secondary sources or not at all in this pass. Treat as unconfirmed. The quote about unseen sounds is Rydstrom's.
- **Once Upon a Time in the West opening.** The core story (pre-recorded music, opening theme dropped for natural sound) is consistent. Details differ on whether the scene was shot silent and which sounds were added later.
- **Eraserhead bathtub recording** (a mic in a bottle floating in a bathtub) comes from one student blog. How long the sound work took is given as nine months in one place and a year in another.
- **Jack Foley's dates** at Universal differ between sources. The claim that he did whole reels in one take was not found.
- **Terminator 2 "condom" sound.** Not found in any source. The dog-food can and the glass in yogurt are documented.
- **Dunkirk.** The Shepard tone and the watch are Zimmer's and Nolan's work on the score; King's part is the real-world sound (for example the dive-bomber sirens). "Motors in the tempo of the music" comes from one account.
- **Cinema loudness and "theatres play at fader 7 or below".** Searched, no source found in this pass. Leave it out.
- **Tati.** Post-synchronised, low-mixed dialogue is supported. No source was found for any specific door-sound anecdote.

---

## Sources read

### Read in full on 2026-12-04 (8 pages)

- https://filmsound.org/articles/designing_for_sound.htm — Randy Thom, "Designing a Movie for Sound" (copyright 1999). Items 2, 3, 57, 58, 59, 60.
- https://www.asoundeffect.com/designing-a-movie-for-sound/ — the same essay with Thom's note that he wrote it in the mid-1990s. Same text, so it is not an independent source.
- https://transom.org/2005/walter-murch/ — Walter Murch, "Womb Tone", "Dense Clarity – Clear Density" and his answers to readers. Items 1, 27, 29, 31, 32, 34, 35, 66.
- https://monoskop.org/images/6/6d/Chion_Michel_Audio-Vision.pdf — Michel Chion, "Audio-Vision: Sound on Screen", translated by Claudia Gorbman, foreword by Walter Murch (full text; the scan has some OCR errors). Items 4, 5, 23, 29, 31, 38, 45, 46, 54, 61 to 65.
- https://filmsound.org/terminology/worldizing.htm — definition of worldizing; quotes Murch's interview and Nick Peck. Item 34, 66.
- http://filmsound.org/presentation/1997.htm — filmsound.org's first glossary of Chion's terms. Items 6, 45, 46.
- https://www.hollywoodreporter.com/news/sound-policy-hurt-locker-20847 — Ottosson interview (Martin A. Grove, 18 February 2010). Items 22, 51.
- https://designingsound.org/2010/03/31/the-hurt-locker-exclusive-interview-with-supervising-sound-editorre-recording-mixer-paul-ottosson/ — Ottosson's written answers. Items 22, 51.

### Excerpt only (search excerpt read, page not opened)

- https://designingsound.org/2009/10/15/walter-murch-special-womb-tone-and-dense-clarityclear-density/ — Murch, encoded/embodied spectrum (excerpt)
- https://www.lucasfilm.com/news/walter-murch-american-graffiti/ — worldizing used in nearly every scene; Murch's credit on the film
- https://en.wikipedia.org/wiki/Walter_Murch — first "Sound Designer" credit; 5.1
- https://cinemontage.org/walter-murch-apocalypse-now/ — Murch on the opening, no fan sound
- https://blog.frame.io/2021/07/14/art-of-the-cut-audio-design-skywalker-sound-randy-thom/ — Thom on the fan/helicopter idea
- https://people.willamette.edu/~gorr/classes/ids252/lectures/DesigningSoundRandyThom.pdf — copy of Thom's essay (excerpts)
- https://randythom.blog/2021/05/01/notes-on-designing-visuals-for-sound/ — Thom on shots that help sound
- https://span2910.commons.gc.cuny.edu/wp-content/blogs.dir/8374/files/2019/08/Chion_Michel_Audio-Vision-edited.pdf — Chion, added value
- https://econtact.ca/19_2/basanta_synchresis.html — Chion, synchresis
- https://www.newleftreview.org/issues/ii104/articles/emma-fajgenbaum-an-aphorist-of-the-cinema — Bresson's lines on eye and ear
- https://danhowescinephile.blogspot.com/2009/12/critique-conversation-of-blood-how.html — Kurosawa autobiography excerpt
- https://starwars.com/news/empire-at-40-ben-burtt-interview — Burtt on organic sound
- https://www.pitt.edu/~kloman/burtt.html — Burtt on The Phantom Menace
- https://www.wikipedia.com/wiki/Lightsaber and https://theperfectresponse.pages.tcnj.edu/?p=6009 — lightsaber sources
- https://sites.tufts.edu/starwarssound/?p=11 and https://nofilmschool.com/star-wars-sound-design — blaster, Chewbacca, TIE fighter
- https://news.disney.com/fun-facts-wall-e-sound and https://news.symbolicsound.com/?p=4035 — WALL-E, Kyma
- https://nerdist.com/article/how-raiders-of-the-lost-ark-sound-effects-created/ and https://jalopnik.com/a-honda-civic-was-in-raiders-of-the-lost-ark-sort-of-1844210184 — Raiders substitutes
- https://www.npr.org/2013/04/13/177153801/jurassic-bark-how-sound-design-changed-our-imaginations — Rydstrom, T. rex
- https://nofilmschool.com/jurassic-park-raptor-noises — raptor sources
- https://designingsound.org/2009/07/09/gary-rydstrom-special-terminator-2-judment-day/ and https://www.filmsound.org/t2/ — Rydstrom, T2
- https://usoproject.blogspot.com/2009/11/saving-private-ryan-music-sound.html?m=1 and https://reverseshot.org/symposiums/entry/1230/saving-private-ryan — Saving Private Ryan
- https://wrightonfilm.com/2008/10/22/from-here-on-in-absolute-silence/ — Rydstrom on contrast (paraphrase)
- https://laist.com/shows/the-frame/mad-max-sound-designer-mark-mangini-was-inspired-by-moby-dick — Mangini, War Rig
- https://musicradar.com/news/dune-sound-designer-reveal-how-created-sound-of-sandworms, https://thewrap.com/dune-sound-mark-mangini-giant-worm-magic-voice, https://www.motionpictures.org/2022/03/dune-oscar-nominated-sound-team-on-sandworms-ornithopters-more/ — Dune
- https://laist.com/news/entertainment/first-man-created-space-flight-anxiety-with-lion-and-snake-sounds and https://www.asoundeffect.com/first-man-sound/ — First Man
- https://designingsound.org/2009/08/06/dane-a-davis-special-the-matrix-part-1/ and https://tonebenderspodcast.com/188-the-sound-of-matrix-resurrections/2/ — Dane Davis
- https://www.motionpictures.org/2018/04/the-a-quiet-place-sound-design-that-makes-audiences-afraid-of-their-own-noise/, https://www.motionpictures.org/2019/01/oscar-watch-a-quiet-places-sound-designers-on/, https://studiodaily.com/2018/04/sound-editors-ethan-van-der-ryn-erik-aadahl-quiet-place-s-seriously-scary-silent-sonic-experience — A Quiet Place
- https://www.mixonline.com/sfp/films-tv/the-resonating-body-in-sound-of-metal and https://www.yahoo.com/entertainment/sound-designer-nicolas-becker-gets-180032832.html — Sound of Metal
- https://www.slashfilm.com/958573/gravitys-crew-had-to-get-creative-to-make-sound-work-in-space, https://www.fast-and-wide.com/more/wideangle/7417-case-study-gravity, https://en.wikipedia.org/wiki/Gravity_(soundtrack) — Gravity
- https://www.asoundeffect.com/oppenheimer-film-sound/, https://www.provideocoalition.com/sound-for-oppenheimer/, https://ca.news.yahoo.com/boldest-sound-oppenheimer-silence-210000937.html — Oppenheimer
- https://www.yahoo.com/entertainment/nolan-movies-too-loud-look-221533682.html and https://www.gamesradar.com/tenet-sound-audio-issues-christopher-nolan — Nolan dialogue debate
- https://en.wikipedia.com/wiki/Dunkirk_(soundtrack) and https://www.sfcv.org/article/inside-the-making-of-dunkirks-landmark-soundtrack — Dunkirk
- https://www.dazeddigital.com/music/article/35200/1/eraserhead-soundtrack-40th-anniversary and https://en.wikipedia.org/wiki/Alan_Splet — Eraserhead
- https://filmmakermagazine.com/?p=123965, https://www.frieze.com/article/crafting-sound-the-zone-of-interest, https://www.sleek-mag.com/article/johnnie-burn-you-can-close-your-eyes-but-you-cant-close-your-ears/ — Johnnie Burn
- https://scrapsfromtheloft.com/movies/ennio-morricone-scoring-once-upon-a-time-in-the-west/ and https://www.tcm.com/articles/12473/once-upon-a-time-in-the-west — Leone and Morricone
- https://the-take.com/read/in-rear-window-what-is-unique-about-the-use-of-sound-and-music — Rear Window
- https://the.hitchcock.zone/wiki/Oskar_Sala and https://core.ac.uk/download/212687589.pdf — The Birds
- https://eefb.org/retrospectives/eduard-artemyevs-compositional-strategies/?pdf=7883 — Tarkovsky and Artemyev
- https://designingsound.org/2007/11/no-country-for-old-men-exclusive-interview-with-sound-designerre-r and https://nofilmschool.com/no-country-sound — Lievsay
- https://www.filmsound.org/foley/jackfoley.htm — Jack Foley
- https://www.mentalfloss.com/entertainment/movies/how-foley-artists-make-horror-movie-sound-effects — Gary Hecker
- https://philipbrophy.com/projects/mediaarts/modernsoundtrack1/03.html — Tati
- https://www.waves.com/mixing-baby-driver-julian-slater and https://studiodaily.com/2018/01/oscar-nominated-sound-mixer-editor-designer-julian-slater-making-baby-driver-move-beat — Baby Driver
- https://www.thewrap.com/why-mank-sound-designer-booked-an-empty-movie-theater-to-make-the-film-sound-old-exclusive-video/ — Mank
- https://www.mixonline.com/?p=137705 — Christopher Boyes
- https://designingsound.org/2011/05/10/david-sonnenschein-special-sound-spheres/ — Sonnenschein
- https://professional.dolby.com/siteassets/content-creation/dolby-atmos/why-dolby-atmos-white-paper.pdf and https://www.soundonsound.com/techniques/mixing-atmos-andy-bradfield — Atmos
- https://backlothelp.netflix.com/hc/en-us/articles/360001794307-Netflix-Sound-Mix-Specifications-Best-Practices-v1-5 — reference levels
- https://en.wikipedia.org/wiki/Wilhelm_scream — Wilhelm scream
- https://www.cambridge.org/core/books/resonant-bodies-in-contemporary-european-art-cinema/sonic-subjection-gaspar-noes-irreversible-and-the-dystopian-limits-of-the-resonant-body/AC3AEC08F2845D446E38EB7B539DD052 and https://www.wikipedia.org/wiki/Irr%C3%A9versible — Irréversible

## Not reached

- **About 37 of the planned 45 page reads.** The Firecrawl daily allowance ran out after eight pages on 2026-12-04; it resets on 2026-12-05 at 14:16 UTC. No other reader was allowed in this pass. To raise the remaining items to [S], re-run and open first: the A Quiet Place pages (item 23, 30), Filmmaker Magazine on Johnnie Burn (36), Sleek (37), A Sound Effect on Oppenheimer (29), the Rydstrom blog (31), NPR on Jurassic Park (13), starwars.com on Burtt (9), Mix on Boyes (10) and on Sound of Metal (24).
- **The refutation searches.** No search for second sources or for critics could run. The "confirmed by N" notes use only the eight pages read.
- **The completeness check beyond Thom, Murch and Chion.** Not reached at all: Tomlinson Holman "Sound for Film and Television"; David Sonnenschein "Sound Design"; Ric Viers "The Sound Effects Bible"; Vanessa Theme Ament "The Foley Grail"; the documentary "Making Waves"; MPSE, CAS and AMPS guidance; NFTS, USC and AFI syllabi. Topics these sources are known to stress and this file still lacks [K, unchecked]: the dialogue edit and ADR workflow, room tone fill under every cut, the split into dialogue, music and effects stems, foley's three passes (feet, moves, specifics), recording with perspective (close and distant takes of the same source), and Sonnenschein's exercises. Add them only after a page is read.
- Thom's later "Notes on Designing Visuals for Sound" and the Iris no. 27 print reference.
- Murch on The Conversation; the full "Touch of Silence" lecture.
- Chion's chapter "The Real and the Rendered" was located but not read closely; his notes on Tati's speech were not found by keyword.
- John Roesch's views on foley; specific props for punches, snow, cloth, horse hooves.
- Ren Klyce on Fight Club punches and the Social Network club scene.
- Skip Lievsay's own words on Gravity; Chris Scarabosio; Lon Bender; Eugene Gearty: nothing found.
- Richard King on recording real Spitfires and his field kit.
- Johnnie Burn on Under the Skin's recording method in detail.
- Soundworks Collection videos, Dolby "The Sound of…" episodes, Tonebenders and Twenty Thousand Hertz transcripts, BAFTA Guru: known to exist [V], not read.
- Cinema loudness practice and the "loudness war" in theatres.
- Sound motifs and sound bridges with a named origin (only the Oppenheimer stomping motif was sourced, from an excerpt; Thom's essay gives the idea in item 58).
