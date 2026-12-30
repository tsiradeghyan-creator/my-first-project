---
name: mult-hit
description: "Decision system for short cartoons (մուլտ) that aim at 1M+ views: pick local or world track, test the idea on blind people before paid generation, test openings, gate the exact release file, measure per viewer and choose the next change. Use for «մուլտ սարքի», «մուլտի գաղափար», «միլիոն վյու», «ինչու չգնաց մուլտը», «ստուգի մուլտը մինչև դնելը», cartoon retention or reach questions, any cartoon project. Not for prompts (film-crew, seedance) and not for full short-drama production (short-drama)."
---

# Mult hit

Reply to Tigran in Armenian. A million is a target, never a forecast: do not promise it and do not give a probability.
The system raises the quality and number of good attempts. The idea does most of the work; gates only protect it.

Methods and sources: [references/methods.md](references/methods.md). Mechanics of 1M+ cartoons: [references/patterns-2026-12.md](references/patterns-2026-12.md). Seven roles and their tests: [references/roles.md](references/roles.md). Tool: `python3 tools/mult/hit.py -h`.

## 0. Count the million first
`hit.py reach` with the account's own views and reach, and the size of the market. If the target needs more than about
10% of everyone in the market, the episode must also travel outside it. Choose the track before writing:

| | local | world |
|---|---|---|
| Lives on | a series people already argue about | a situation anyone knows |
| Dialogue | Armenian, the joke may be in the words | none, or not needed; the joke is in the action |
| Blind readers | may know the series | do not know the series, watch without sound |
| Job | sends and comments, the core audience | reach outside the language |

Default mix: two local, one world. Same characters, look and signature in both. Review the mix after 10 episodes.
An episode that tries to be both usually fails the world test; make two.

## 1. Idea (cheap, many)
Write 10 one-line ideas, keep 3. Each needs: want, choice, two outcomes that LOOK different, what it costs the hero,
and one sentence naming who sends it to whom ("a sister to her brother: this is you"). No sender, no episode.

## 2. Animatic before generation
Draw the poses as rough stills with scratch sound at final length. Show it to at least 6 people outside the project
who get no explanation. Ask: what happened? what if the hero chose the other way? who would you send it to?
Record answers in `idea.json` (template in `tools/mult/templates/`), run `hit.py idea`. STOP = rewrite, do not generate.
AI readers may find mistakes; they never count as readers here.

## 3. Script lock
Each project has one `profile.json` (hero, voices, rules, rights, who has the last word) and each episode one `log.jsonl`.
Every reading goes in with `hit.py read`, FAIL included. `hit.py script` stays STOP until each objection is answered:
`fixed` needs a changed file and a new PASS from someone else, `rejected` needs the approver's reason. Editing the
text does not clear an objection. Never answer in the approver's name: quote the objection to Tigran and wait.

## 4. Production
Fix the final length on the animatic. No paid video for a beat that is not in the approved length, and none before
`hit.py script` says GO. Cutting a finished film down afterwards throws away paid shots and sometimes the point.
`film-crew` first, then the model skill. Frame 1 already shows the hero and the disturbance: no logo, no title, no
greeting. By second 2 a stranger can say what is wrong. The hero's face returns before the final hit.
The last frame leads back into the first when the story allows it.

## 5. Openings
Make 2 or 3 openings for one body. Compare them as trial reels where the account has the feature: same body, same
length, same hour, one change. Compare skip rate and sends per 1,000 viewers at 24 h. Two versions with small numbers
are a hint, not proof. Trial reels start with non-followers; do not compare them with a normal post.

## 6. Release gate
First `hit.py speech`: right words, right speaker, right voice in the edit. A word corrected by hand in the transcript
stays open until an Armenian speaker hears it in the final mix without subtitles. The tool compares the edit list, not
the sound: the same listener says who is speaking. A silent story gives N/A, not a pass. Then
`hit.py release profile.json log.jsonl release.json FINAL.mp4`. It binds the review to the sha256 of the exact file and
stops on black or frozen picture, no sound, self-review, filler notes, open objections and rights without a document.
A new cut means a new review. The tool cannot know whether a person really watched: that stays on the named person.
After Tigran publishes, `hit.py publish` ties the reel ID to that file; it refuses when Instagram shows another length.
Post as a Collab with the author's or cast's larger page when they agree. Publishing is always Tigran's own click.

## 7. Measure and choose one change
Same screen, at 3 (±0.5) / 4.5 (±0.25) / 24 (±3) / 72 (±6) / 168 (±12) h, `hit.py measure now.json baseline.json --published published.json`. Never mix ages, screens or trial with normal.

| What you see | Change next |
|---|---|
| Sends hold, early loss is high | opening only |
| Early hold is good, sends are low | the idea: who sends it and why |
| Both good, reach stops | track or distribution: Collab, world version |
| Both low | drop the format after 3 tries |
| A second is missing | write UNKNOWN |

One change per episode, written down before release together with what result would prove it wrong.
Compare with the account's own episodes, not with other people's hits.

## Subagents (added 2026-12-30)
The coordinator (main session) holds the decisions and is the only one that writes files. Writing and directing stay
with it (`film-crew` for shots). Read-only helpers in `.claude/agents/` run in parallel, get a narrow brief and
return a short verdict. Each run costs tokens, so call them only here:

| Step | Agent | Give it |
|---|---|---|
| before a decision that rests on a number | `mult-evidence` | the question and where to look |
| 1 Idea, 3 Script lock | `mult-blind-reader` | the scene only, without your opinion |
| 1, 3 and any Armenian text for a client | `mult-armenian-ear` | all lines, not only changed ones |
| 6 Release gate | `mult-release-qa` | the exact file and what is silent or black on purpose |
| order hunting | `mult-buyer-scout` | offer, market, known partners, names to skip |

If the agent type is not loaded yet, give a general-purpose agent the card file to read. An AI reader never counts as
one of the 6 people in step 2. A FAIL reaches Tigran word for word.

## When the goal is orders, not views
Write the goal before the first episode. For orders count each week: offers sent, replies, meetings, paid orders.
Views and reach explain these numbers, they do not replace them. A series sells only next to an offer page and direct
letters. Real brands appear in our own episodes only with their written consent; before that the brand is invented.
Tigran sends every letter himself. After 20 offers with no meeting change the offer, not the cartoon.

## Rules
- Cut times, shot counts and beats belong to one cut. A new cut starts with them empty; never inherit them.
- One current premise per episode. A script import must keep every beat, silent ones included (`count`).
- A vote or question at the end is optional. Remove the hero's decision: if nothing changes, rewrite.
- Shares per view and shares per viewer are different numbers; keep the source's own name for each.
- The next episode outranks the next audit: fix what was reproduced, then make the film.
- Before a second project's text leaves the desk: `hit.py leak own.json other.json FILES`. Zero hits; a person checks paraphrase.
- A new project starts with an empty baseline and its own profile (world, hero, voice, look, rights, audience).
  Nothing passes from another project unless it worked in two.
- Real actors and characters owned by a broadcaster: written consent and rights before release. Never invent consent.
- Repository is public: no private metrics, audits, consents or unreleased scripts in commits.
- Paid generation only after Tigran's yes or inside a written credit cap.
