# Sound design in feature films: techniques, rules, toolkit

Reference for the Sound department of an AI film crew (short films and reels, 15-180 s; audio lines inside video-generation prompts).

**Read this first: how far the sources were checked.** In this session only web search worked. Every direct page read failed (filmsound.org, transom.org, designingsound.org, wikipedia.org and web.archive.org were blocked by the session network; Firecrawl had no credits; the Perplexity reader gave a network error). So **no item below is a full [S]**. The best mark here is **[S, excerpt]**: a search excerpt of the named page was read, not the whole page. Quotes are copied from those excerpts and are under 20 words. Each item says whether the excerpt is the maker's own words or someone's report or analysis.

Status marks: [S] = source read in full (none in this file) · [S, excerpt] = only a search excerpt was read · [V] = a known video/page exists, content not read · [K] = own knowledge, unchecked.

Already known and not repeated here: Murch's "two and a half" rule, the five-layer ceiling, J-cut and L-cut, silence before a hit.

---

## Techniques

### 1. Principles

**1. Encoded vs embodied sound — Walter Murch**
Sound runs on a spectrum. Speech is "encoded" (it carries a code you must decipher), music is "embodied" (felt directly). Sound effects sit in between and can lean either way; a doorbell is an effect that works like a word.
Film: essay "Dense Clarity, Clear Density"; examples from Apocalypse Now.
Use: for each beat choose which end leads. If a line of speech matters, keep the other layers at the embodied end (tone, music), not other "coded" sounds such as a second voice, a phone ring or a siren.
Prompt line: "One clear spoken line; under it only a soft low room tone, no other voices, no alarms."
[S, excerpt] (report of Murch's own essay) https://designingsound.org/2009/10/15/walter-murch-special-womb-tone-and-dense-clarityclear-density/ · original essay: https://transom.org/2005/walter-murch/ [V]

**2. "Starve the eye to energize the ear" — Randy Thom**
If the picture holds back information, the audience starts listening. Thom's essay puts it as starving the eye to energize the ear, and the reverse.
Film: essay "Designing a Movie for Sound" (written mid-1990s, printed in Iris no. 27, 1999).
Use: plan at least one shot per short where the image hides the source (darkness, a back, a closed door, fog) and the sound tells the story.
Prompt line: "Dark hallway, nothing visible; slow footsteps on wood approach from the left, a key turns."
[S, excerpt] (summary of Thom's own essay, wording not checked against the original) https://www.asoundeffect.com/designing-a-movie-for-sound/ · original: https://filmsound.org/articles/designing_for_sound.htm [V]

**3. Design the shot so sound has room — Randy Thom**
Sound is not something added at the end. Thom names kinds of shot that help it: extreme long shots, where one can "hear the fullness or emptiness of a vast landscape", and shots with both dynamics and mystery. He also says audiences read sound with emotion, not intellect.
Film: same essay; his later "Notes on Designing Visuals for Sound".
Use: the Sound department speaks before the shot list is locked. Ask for one wide, quiet shot and one ambiguous shot; mark them "sound leads".
Prompt line: "Extreme wide desert shot; only wind across sand and one distant engine, very small in the space."
[S, excerpt] (Thom's own essay, via excerpts) https://people.willamette.edu/~gorr/classes/ids252/lectures/DesigningSoundRandyThom.pdf · https://randythom.blog/2021/05/01/notes-on-designing-visuals-for-sound/

**4. Added value — Michel Chion**
A sound adds information and feeling to an image in such a way that the audience believes it was already in the picture. This is why good sound work looks unnecessary.
Source: "Audio-Vision" (English translation by Claudia Gorbman, 1994).
Use: for every shot ask what the sound should make the picture mean (heavy or light, wet or dry, safe or unsafe) and write that, not just "sound of X".
Prompt line: "The door closes with a heavy, final, vault-like thud."
[S, excerpt] (Chion's own text, via a course PDF excerpt) https://span2910.commons.gc.cuny.edu/wp-content/blogs.dir/8374/files/2019/08/Chion_Michel_Audio-Vision-edited.pdf

**5. Synchresis — Michel Chion**
When a sound and a visual event happen at the same instant, the mind welds them together, even if the sound is not the "real" one. Chion: "the spontaneous and irresistible weld" between what is heard and what is seen.
Use: this is the licence for every substitute sound in this file. In AI video, a hard sync point (hit, step, door) matters more than a realistic source. Name the frame event the sound must land on.
Prompt line: "A sharp wooden crack exactly on the moment the fist lands."
[S, excerpt] (Chion quoted in an article) https://econtact.ca/19_2/basanta_synchresis.html

**6. Rendering, not reproduction — Michel Chion**
Film sound is chosen to convey the feeling of an event, not to copy its real acoustics. The glossary wording: sounds used "to convey the feelings or effects associated with the situation on screen".
Use: describe the effect on the body (weight, speed, pain, cold), then pick the sound. A fall can be a bass drop plus cloth, not the real small thump.
Prompt line: "His fall lands as a deep, heavy body thud with a rush of cloth."
[S, excerpt] (glossary paraphrase of Chion, not his own sentence) http://filmsound.org/presentation/1997.htm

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
[S, excerpt] (Burtt's own words in interviews) https://starwars.com/news/empire-at-40-ben-burtt-interview · https://www.pitt.edu/~kloman/burtt.html

**10. If it is not story, it is not in the track — Christopher Boyes**
Boyes, on the discipline of mixing: "it's not part of the story, it doesn't belong in the track."
Film: Avatar films.
Use: the last pass on any sound plan is deletion. For each layer ask what story fact or feeling it carries. If none, cut it.
[S, excerpt] (Boyes's own words; context of the sentence not read) https://www.mixonline.com/?p=137705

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
Ottosson: "we always played it from the perspective of the person we were with." He also kept it organic, with no "cool" over-the-top effects, and described a blast as something that kills by expanding air, so it is felt more than heard. The film gains suspense by holding back the expected movie explosion.
Film: The Hurt Locker (2008).
Use: before writing any sound, write whose ears we have in this shot. Distance, muffling and loudness follow from that.
Prompt line: "Heard from inside the helmet: his own breathing close and loud, the street muffled and far."
[S, excerpt] (Ottosson's own words) https://www.hollywoodreporter.com/news/sound-policy-hurt-locker-20847 · https://designingsound.org/2010/03/31/the-hurt-locker-exclusive-interview-with-supervising-sound-editorre-recording-mixer-paul-ottosson/

**23. The "sonic envelope" — John Krasinski, Erik Aadahl, Ethan Van der Ryn**
Early on they decided to build a "sonic envelope" for the deaf daughter's point of view. With her cochlear implant on, the audience hears a low hum. Inside that envelope is a second one: complete silence, when she switches it off. A Neumann KU 100 binaural head is named for defining the implant sounds.
Film: A Quiet Place (2018).
Use: give one character a private sound state and cut into it hard, on a close-up. State it as a switch: world sound off, inner sound on.
Prompt line: "Cut to her hearing: all outside sound drops away, leaving a faint low hum and her heartbeat."
[S, excerpt] (makers' own words in press interviews) https://www.motionpictures.org/2018/04/the-a-quiet-place-sound-design-that-makes-audiences-afraid-of-their-own-noise/ · https://studiodaily.com/2018/04/sound-editors-ethan-van-der-ryn-erik-aadahl-quiet-place-s-seriously-scary-silent-sonic-experience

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
[S, excerpt] (Murch's and Randy Thom's own accounts) https://cinemontage.org/walter-murch-apocalypse-now/ · https://blog.frame.io/2021/07/14/art-of-the-cut-audio-design-skywalker-sound-randy-thom/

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
[S, excerpt] (Nolan's and King's own words in interviews) https://www.asoundeffect.com/oppenheimer-film-sound/ · https://www.provideocoalition.com/sound-for-oppenheimer/ · https://ca.news.yahoo.com/boldest-sound-oppenheimer-silence-210000937.html

**30. Subtract until every remaining sound is dangerous — Ethan Van der Ryn and Erik Aadahl**
Van der Ryn: most people think sound work is about how much you add, but here "It was about how much we could take out." Creature vocals were cut back; the clicks are based on animals that echolocate.
Film: A Quiet Place (2018).
Use: in a suspense short, limit the scene to two or three tiny sounds (floorboard, breath, cloth). Any loud sound then becomes a story event.
Prompt line: "Near silence: bare feet on sand, held breath; one wooden creak sounds dangerously loud."
[S, excerpt] (makers' own words) https://www.motionpictures.org/2019/01/oscar-watch-a-quiet-places-sound-designers-on/ · https://qz.com/quartzy/1246604/how-the-sound-designers-of-a-quiet-place-created-primal-terror-out-of-total-silence

**31. Contrast: loud only reads next to quiet — Gary Rydstrom**
Reported view: effective sound design begins with contrast; to make a sound seem loud, sandwich it between quiet sounds; silence can be treated as a type of sound.
Use: mark the loudest moment of the short first, then plan the quiet on both sides of it. In a 15 s reel this is usually one peak only.
Prompt line: "Very quiet room, then one sudden loud gunshot, then a ringing quiet again."
[S, excerpt] (a blog's paraphrase of Rydstrom, not his own sentence) https://wrightonfilm.com/2008/10/22/from-here-on-in-absolute-silence/

**32. Cut from a crescendo to nothing — Gravity**
The film opens with an almost uncomfortably loud crescendo over the titles, then cuts to Earth and sudden silence. Sound drops out on wide shots of space and builds back gradually. Composer Steven Price: the score was to be "psychological and emotional", not descriptive.
Film: Gravity (2013).
Use: a hard cut from peak loudness to near silence is a reliable opener or closer for a reel. Put it on a cut, never on a fade.
Prompt line: "Rising roar builds to a peak and cuts instantly to dead quiet on the wide shot."
[S, excerpt] (analysis plus Price's own words) https://en.wikipedia.org/wiki/Gravity_(soundtrack) · https://www.fast-and-wide.com/more/wideangle/7417-case-study-gravity

**33. Dialogue as one more sound: a disputed choice — Christopher Nolan, Richard King**
Nolan has defended mixing dialogue under or inside effects, using it like a sound effect to show how loud a place is, and says he aims for clarity of story and emotion through picture and sound together. King calls it a visceral, full-body approach. Critics and audiences complained about unintelligible lines, strongly for Tenet; a mixer told Variety that a mix made in a perfect room can translate very differently in other theatres.
Films: Interstellar (2014), Tenet (2020).
Use: for shorts watched on phones, do the opposite unless the line is truly disposable: words that carry story stay clear. If a line is buried on purpose, the picture must carry its meaning.
[S, excerpt] (Nolan's and King's own statements, reported; the complaints are reported too) https://www.yahoo.com/entertainment/nolan-movies-too-loud-look-221533682.html · https://www.gamesradar.com/tenet-sound-audio-issues-christopher-nolan

### 5. Ambience and space

**34. Worldizing — Walter Murch**
Play a finished recording through a speaker in a real place and record it again, so it takes on that place's acoustics. For American Graffiti Murch and Lucas played the radio show from one Nagra in a backyard and recorded it on a second Nagra about fifty feet away, moving the microphone while Lucas turned the speaker through 180 degrees. Lucasfilm says nearly every scene used it. Murch points to Welles's Touch of Evil as an earlier case.
Film: American Graffiti (1973); also THX 1138 and Apocalypse Now by reputation [K].
Use: any music or voice that lives inside the scene must be described with its place and device: small speaker, next room, across a car park, drifting in and out.
Prompt line: "Old rock-and-roll from a car radio across the parking lot, thin, echoing off buildings, drifting with the wind."
[S, excerpt] (definition from filmsound.org; the backyard account is Murch's own, quoted there) https://filmsound.org/terminology/worldizing.htm · https://www.lucasfilm.com/news/walter-murch-american-graffiti/

**35. Room tone as the world itself — Alan Splet and David Lynch**
Lynch describes the Eraserhead sound not as music but as tones: "room tones, tones of an industrial city". The pair listened to stock effects, then chose to record everything from scratch and re-pitch and re-edit it, close to musique concrète. They worked on the sound for many months.
Film: Eraserhead (1977).
Use: give every location one named, pitched tone (radiator hiss, far factory hum, fridge drone). Changing or removing that tone is a story move.
Prompt line: "Constant low industrial drone and radiator hiss fill the small room; no music."
[S, excerpt] (Lynch's own description plus journalism) https://www.dazeddigital.com/music/article/35200/1/eraserhead-soundtrack-40th-anniversary · https://en.wikipedia.org/wiki/Alan_Splet

**36. "Film 1 and Film 2": the film you see and the film you hear — Johnnie Burn and Jonathan Glazer**
Burn: "We described it as Film 1 and Film 2, the film you see and the film you hear." The picture is a family drama; the sound, all off-screen, is the camp next door. He spent about a year and a half recording on location, wanted it to "feel like a found document", and the set had about 20 hidden microphones. A press headline mentions a 600-page research document.
Film: The Zone of Interest (2023).
Use: the strongest tool for a short with a limited image budget. Keep the picture calm and ordinary; put the real event in off-screen sound that no one on screen reacts to.
Prompt line: "Quiet sunny garden; beyond the wall, faint distant shouting, dogs, machinery and a low furnace roar."
[S, excerpt] (Burn's own words in interviews; the 600-page figure is a headline only) https://filmmakermagazine.com/?p=123965 · https://www.frieze.com/article/crafting-sound-the-zone-of-interest · https://www.motionpictures.org/2024/01/the-zone-of-interest-sound-designer-johnnie-burn-on-creating-the-soundscape-from-hell/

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
[S, excerpt] (film history sources quoting Simi and Morricone) https://scrapsfromtheloft.com/movies/ennio-morricone-scoring-once-upon-a-time-in-the-west/ · https://www.tcm.com/articles/12473/once-upon-a-time-in-the-west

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

### 7. Sound against or with picture

**45. Anempathetic sound — Michel Chion**
Sound, usually music inside the scene, that shows "conspicuous indifference" to what is happening, which makes the moment more tragic. Chion's example: a radio keeps playing a happy tune after the person who switched it on has died. The opposite, empathetic sound, matches the mood.
Use: for a death, break-up or shock, keep a cheerful source running (radio, toy, ringtone) and do not let it react.
Prompt line: "A cheerful pop song keeps playing from a small kitchen radio over the still, silent room."
[S, excerpt] (Chion's glossary as reproduced online) https://monoskop.org/images/6/6d/Chion_Michel_Audio-Vision.pdf · https://en.wikipedia.org/wiki/Anempathetic_sound

**46. The acousmêtre: a voice with no body — Michel Chion**
Acousmatic sound is heard without its cause being seen. An acousmêtre is, in the glossary's words, a kind of invisible voice-character with mysterious powers. The power lasts while the source stays unseen; showing the body ("de-acousmatization") ends it. The usual examples, the Wizard of Oz and Mother in Psycho, are from memory here [K].
Use: keep a threatening or all-knowing speaker off-screen for the whole short, or reveal them only in the last shot.
Prompt line: "A calm male voice speaks from somewhere unseen in the room, close and dry; nobody is visible."
[S, excerpt] (glossary paraphrase) http://filmsound.org/presentation/1997.htm · https://en.wikipedia.org/wiki/Acousmatic_sound

**47. No score: designed sound and the quiet between — Alfred Hitchcock, Oskar Sala, Remi Gassmann**
The Birds has no conventional score. Bird cries and wing-beats were produced electronically, mostly on Sala's Mixtur-Trautonium, with Gassmann. Bernard Herrmann is credited as sound consultant. Critics stress the screeches and "the eerie quiet in between".
Film: The Birds (1963).
Use: for horror and unease, replace music with one slightly unnatural version of a natural sound, and leave gaps.
Prompt line: "No music. Harsh, slightly electronic bird shrieks and wing-beats swell, then stop dead."
[S, excerpt] (film history and scholarship; Herrmann's real role is disputed, see Corrections) https://the.hitchcock.zone/wiki/Oskar_Sala · https://core.ac.uk/download/212687589.pdf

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
On The Hurt Locker the sound team did not know which scenes would get music, so each scene had to work with sound alone and sound real.
Use: write the sound plan so the short works with the music muted. Music is then a choice, not a patch.
[S, excerpt] (Ottosson's own account, summarised) https://designingsound.org/2010/03/31/the-hurt-locker-exclusive-interview-with-supervising-sound-editorre-recording-mixer-paul-ottosson/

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
[S, excerpt] (Chion's text and Sonnenschein's own article, via excerpts) https://designingsound.org/2011/05/10/david-sonnenschein-special-sound-spheres/ · Sonnenschein's book steps were not found.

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

Only gear and software that a source excerpt names. Nothing here was checked on the maker's full page.

| Tool | Who / where | Mark and source |
|---|---|---|
| Kyma (Symbolic Sound) | Ben Burtt, WALL-E's voice; a 2024 interview with Burtt on the maker's site | [S, excerpt] https://news.symbolicsound.com/?p=4035 · https://news.disney.com/fun-facts-wall-e-sound |
| Two Nagra tape recorders, a speaker and a moving microphone | Murch and Lucas, worldizing for American Graffiti | [S, excerpt] https://filmsound.org/terminology/worldizing.htm |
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

"Read" here means a search excerpt only. No page was opened in full.

- https://designingsound.org/2009/10/15/walter-murch-special-womb-tone-and-dense-clarityclear-density/ — Murch, encoded/embodied spectrum (excerpt)
- https://filmsound.org/terminology/worldizing.htm — definition of worldizing, Murch's backyard account (excerpt)
- https://www.lucasfilm.com/news/walter-murch-american-graffiti/ — worldizing used in nearly every scene; Murch's credit on the film
- https://en.wikipedia.org/wiki/Walter_Murch — first "Sound Designer" credit; 5.1
- https://cinemontage.org/walter-murch-apocalypse-now/ — Murch on the opening, no fan sound
- https://blog.frame.io/2021/07/14/art-of-the-cut-audio-design-skywalker-sound-randy-thom/ — Thom on the fan/helicopter idea
- https://www.asoundeffect.com/designing-a-movie-for-sound/ — Thom's essay, background and "starve the eye"
- https://people.willamette.edu/~gorr/classes/ids252/lectures/DesigningSoundRandyThom.pdf — copy of Thom's essay (excerpts)
- https://randythom.blog/2021/05/01/notes-on-designing-visuals-for-sound/ — Thom on shots that help sound
- https://span2910.commons.gc.cuny.edu/wp-content/blogs.dir/8374/files/2019/08/Chion_Michel_Audio-Vision-edited.pdf — Chion, added value
- https://econtact.ca/19_2/basanta_synchresis.html — Chion, synchresis
- http://filmsound.org/presentation/1997.htm — glossary: rendering, acousmêtre
- https://monoskop.org/images/6/6d/Chion_Michel_Audio-Vision.pdf — Chion glossary: anempathetic sound, audiovisual contract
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
- https://www.hollywoodreporter.com/news/sound-policy-hurt-locker-20847 and https://designingsound.org/2010/03/31/the-hurt-locker-exclusive-interview-with-supervising-sound-editorre-recording-mixer-paul-ottosson/ — Ottosson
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

- **Any full page.** filmsound.org, transom.org, designingsound.org, en.wikipedia.org did not resolve from this session (they need to be allowed in the session's network settings); web.archive.org was refused by the fetch tool; Firecrawl had no credits until 14:16 UTC on 2026-12-04; the Perplexity page reader returned a network error. To raise these items to [S], re-run with those hosts allowed, starting with Thom's essay, Murch's Transom essay, the Chion glossary and the A Sound Effect interviews.
- Murch's Transom essay itself ("Dense Clarity, Clear Density") and The Conversation.
- Thom's full essay text (the "starve the eye" sentence is from summaries).
- Chion: "materialising sound indices" (no definition found); the acousmêtre examples.
- Sonnenschein's book method; Tomlinson Holman "Sound for Film and Television"; Ric Viers "The Sound Effects Bible"; Vanessa Theme Ament "The Foley Grail" — none reached.
- John Roesch's views on foley; specific props for punches, snow, cloth, horse hooves.
- Ren Klyce on Fight Club punches and the Social Network club scene.
- Skip Lievsay's own words on Gravity; Chris Scarabosio; Lon Bender; Eugene Gearty — nothing found.
- Richard King on recording real Spitfires and his field kit.
- Johnnie Burn on Under the Skin's recording method in detail.
- Soundworks Collection videos, Dolby "The Sound of…" episodes, "Making Waves" documentary, Tonebenders and Twenty Thousand Hertz transcripts, MPSE, CAS, BAFTA Guru — known to exist [V], not read.
- Cinema loudness practice and the "loudness war" in theatres.
- Sound motifs and sound bridges with a named origin (only the Oppenheimer stomping motif was sourced).
