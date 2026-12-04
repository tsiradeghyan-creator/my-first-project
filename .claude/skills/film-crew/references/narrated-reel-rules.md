# Narrated reel rules — one line, one shot

**Built:** 2026-12-03 · **Status:** unreviewed (Tigran approved the list in chat, has not read this file)
**Use:** any short where a voiceover or a music track carries the story and nobody speaks on screen: brand
legends, fairy-tale retellings, "an object tells its story", history in 60 seconds, explainers, ads with narration.
Not for dialogue or acting scenes; those go through the full crew and a lip-sync model.

**Based on:** measured shot data from four public Instagram reels by one Russian-language creator (@ilyafiltih),
read through an Apify video-breakdown actor on 2026-12-03, plus standard documentary and advertising practice.
Cut counts are measured. Shot descriptions came from the actor's vision model; nobody here watched the frames.
Describe craft, never copy a reel.

---

## 1. The base rule

**One line of narration = one shot.** The script is the shot list. Each sentence gets one image; the cut falls on
the end of the sentence (or on the beat, when there is only music).

**Write the line for the shot.** Every sentence must hold one visible object or one visible action. "She was
unhappy for years" gives no shot. "She washed the same forty plates every evening" gives one. If a line cannot be
drawn, rewrite the line, not the prompt.

Why it suits AI generation:
- shots are independent, so a failed one is regenerated alone;
- the voice carries continuity, so character drift between shots is forgiven;
- no lip-sync, the weakest point of every video model;
- the budget is known before the first generation: lines × takes.

Limits:
- it is illustrated narration, not a scene; no acting, no pause between two people;
- equal lines give an equal rhythm, and the reel goes flat (see §4);
- all the weight sits on the text. A weak script cannot be saved by pictures.

---

## 2. Documentary rules

1. **Text and picture never say the same thing.** The voice gives the fact, the picture gives the feeling or the
   irony. "He was the richest man in the city" over a shot of him eating alone.
2. **Detail shots (B-roll).** Hands, a key, a cup, a seam. A detail is cheap to generate, hides faces, and covers
   any line.
3. **Slow move on a still (Ken Burns).** A 3-5% push or slide on a still image. Often cleaner than generated motion
   and almost free.
4. **Archive styling.** Old photograph, newspaper column, letter, map, ticket. It reads as proof and needs no
   character consistency.
5. **Reconstruction shown in part.** Silhouette, back, shadow, hands. Never the full face of a real person.
6. **One named person instead of a big theme.** Not "the war", but one baker on one street in one year.
7. **Silence after the key line.** One to two seconds with no voice. The shot holds.
8. **Sound before picture (J-cut).** The next shot's sound starts under the current one.

## 3. Advertising rules

9. **The first two seconds are a separate job.** Write the hook last. A year, a number or one shocking image.
10. **One reel = one idea.** If the idea needs "and also", it is two reels.
11. **Loop.** The last shot returns to the first image or line, so a replay feels like a continuation.
12. **Mnemonic object.** One object that returns three or four times (a red shoe, a ring, a suitcase) and changes
    meaning by the end.
13. **Show the result, not the process.**
14. **On-screen text for silent viewing.** Word-by-word subtitles or one key word per shot.
15. **The last shot is the longest.**

Start with 1, 6, 11 and 12: they are script decisions and cost nothing. Rules 2, 3 and 5 save generation money.

---

## 4. Pacing, measured

| Reel type | Length | Shots | Average shot | Picture | Sound |
|---|---|---|---|---|---|
| Wordless, cut to music (fashion, hyperreal) | 27 s | 34 | 0.78 s | every cut on the beat | music only |
| Satirical fairy-tale retelling (2D cartoon) | 72 s | 43 | 1.56 s | mostly static frames | voice, no music |
| Warm nostalgic story (vintage film look) | 84 s | 32 | 2.62 s | slow moves | voice + orchestra |
| Brand scandal story (one illustration style) | 119 s | 32 | 3.22 s | about 27 of 32 shots static | voice + word-by-word subtitles |
| Brand-symbol legend, series ep. 2 (dark painted 2D), 6.5 M plays | 107 s | about 24 | about 4.5 s | static paintings, slow parallax, dissolves only | male voice + strings and piano + small object sounds + phrase captions |

What to take from it:
- pick the average shot length from the tone before writing: under 1 s for music, 1.5 s for comedy, 2.5-3 s for a
  story that should be felt;
- generate 4-5 s, keep the best 1-3 s;
- a static frame is normal. Movement is saved for the shots that matter;
- the last shot ran 16 s in the longest reel. Hold the ending;
- one visual style per series, fixed in the first shot and never changed;
- break the rhythm at the key moment: after a run of short shots, one long one.

---

## 4a. The legend formula, measured on the strongest example

Measured 2026-12-04 on a student reel of the same school (fashion-symbol series "Символы", episode 2, 107 s,
about 6.5 million plays) and checked against episode 3 of the same series (101 s). Narration text and its timing
come from a speech transcript (measured). Shot counts and descriptions come from a vision model (approximate);
its cut detector found no hard cuts in either reel, so the shots are joined by dissolves (not checked by eye).

1. **The hook is a secret about a known thing.** "A poisonous flower was sewn into the hem of every dress. By
   hand. And the woman was never told." Episode 3: "Not a logo hangs on the bags, but a votive heart." First
   sentence under 4 s, no greeting, no name of the creator.
2. **Series title in the first shot:** series name, subject, episode number, small and handwritten.
3. **Slow pace:** about 4.5 s a shot, about 2.2 words a second (236 words in 107 s, 33 sentences).
4. **Short sentences as accents:** five of 33 sentences are one to three words ("By hand." "He opened it."
   "Lily of the valley." "52 years."). Each gets its own shot or a held beat.
5. **One hero object** in about half the shots (the flower, the heart). People are shown by hands, backs and
   rooms; faces are rare.
6. **One painted style for the whole series,** almost every shot static with slight parallax and one living
   element (candle, dust, curtain).
7. **Structure:** secret, then the person and his belief, then a chain of dates and objects, then a twist (the
   flower gives no scent, it had to be rebuilt from chemistry), then his death, then the object outlives him.
8. **The last line is an aphorism that closes the loop,** over a return to the opening object: "The talisman
   outlived the one who believed in it."
9. **Sound:** one deep narrator, quiet strings and piano, two or three object sounds (needle, wind). Captions run
   phrase by phrase at the bottom.

---

## 5. Who reads what

- **Director:** §1, rules 1, 6, 9, 10, 11, 12. Checks every line for a visible object or action.
- **Production Designer / Costume:** rules 4 and 12 (the archive objects, the mnemonic object and its states).
- **DP / Camera Operator:** rules 2, 3, 5. Decides which shots move at all.
- **Editor:** rules 7, 8, 15 and §4. Cuts on the sentence end or the beat; marks the one place where rhythm breaks.
- **Sound:** rules 7, 8, 14. Voice first, then music under it, then two or three signature sounds.

For attention inside a single frame (staging, light, cut logic), read `audience-grab-rules.md` next to this file.
