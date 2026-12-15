---
name: ig-agents
description: Tigran's Instagram agent team for @maghakianscripts and Ani Maghakyan's page (@ani_maghaqia) — four agents (trends+ideas, scriptwriter, editor/designer, analytics+comments) that run on a schedule and in the same session after his approval. Use for scheduled "IG ideas" / "IG analytics" runs, when Tigran answers an ideas list with numbers («2-ը ու 4-ը հաստատում եմ»), or says «ագենտներ», «ինստայի համակարգ», «գաղափարներ տուր էջի համար», «վերլուծիր էջը», «քոմենթներին պատասխան գրի». Not for global trend research (trend-scout) or one-off studio copy (ani-digital-marketing).
metadata:
  version: 1.0.0
  created: 2026-12-07
  model: built after @harutyunyan_ed's 6-agent reel (2026-10-24, 17.5 k plays, 552 comments on a keyword CTA)
---

# IG agents — two pages, four agents, one pipeline

Tigran asked (2026-12-07) for a system like @harutyunyan_ed's: agents that find trends, write ideas and
scripts, edit, analyse every post and answer comments, so he only approves and appears on camera.
Pages: `@maghakianscripts` and Ani's `@ani_maghaqia`. Mode: automatic on a schedule.
Comment/DM tool: free only (see `agents/4-analytics-comments.md`).

## The pipeline
```
[scheduled, Mon/Wed/Fri]  1. Trends + ideas  ──► ig/<page>/board.md  (5 ideas per page, numbered)
                                                    │  Tigran answers in the same session: «M2, A1 հաստատում եմ», or gives feedback
                                                    ▼
[same session]            2. Scriptwriter     ──► script / carousel text / caption ×3 / keyword CTA
                                                    │  Tigran approves or corrects the text
                                                    ▼
[same session]            3. Editor/designer  ──► reel MP4 or carousel PNGs (reels/engines), sent as files
                                                    │  Tigran publishes, writes the post link back (or the agent finds it)
                                                    ▼
[scheduled, weekly Mon]   4. Analytics + comments ──► ig/analytics.md, ig/learnings.md, comment-reply drafts, keyword lists
```
Every rejection or correction from Tigran becomes one line in `ig/learnings.md` (per page). Agents 1 and 2
read it before every run, so ideas get "closer to how he thinks" — this is the learning loop from the model reel.

## Night shift (added 2026-12-15)
`maghakian-reel-bots` makes one faceless voice reel for @maghakianscripts every night (Grok Bot scheme: six bots, human-edited manuals in Drive «Maghakian Content Bots», a separate Critic, approval before publishing). Its reels land on `ig/maghakianscripts/board.md` under «Դիզայնը պատրաստ» with id `M-MMDD-B`.

## Files
- `pages/maghakianscripts.md`, `pages/ani_maghaqia.md` — audience, goals, pillars, voice, peers to watch, CTAs, sources of facts.
- `agents/1-trends-ideas.md`, `agents/2-scriptwriter.md`, `agents/3-editor.md`, `agents/4-analytics-comments.md` — each agent's procedure.
- `apify.md` — actors, inputs and spend caps.
- Data (repo root): `ig/maghakianscripts/board.md`, `ig/ani_maghaqia/board.md`, `ig/analytics.md`, `ig/learnings.md`, `ig/comments/`.
- Engines: `reels/engines/` (reel engine, shattered-glass carousel, fonts, logo) — see its README.

## Hard rules (Tigran's standing rules — check before every output)
1. Replies to Tigran in Armenian only, headings + bullets. Prompts for AI tools in English.
2. **No invented facts.** Loglines, synopses, dates, numbers come from a primary source (Ani's script/bible,
   Tigran, the studio site, the broadcaster) and are cited in the board. The site can be wrong: the
   «Բեկորներ» logline on maghakianscripts.com was rejected by Tigran on 2026-12-07 — for Ani's projects ask
   for the primary material before writing story content.
3. Any text to publish: living modern Eastern Armenian, no calques, run the `humanizer` rules; captions and
   replies always in 2–3 variants.
4. Visuals: real Maghakian logo only; colours black/white/graphite + one red #D90429 (Maghakian page);
   Armenian fonts from fonter.am (bundled in `reels/engines/fonts`); glyph check, no empty boxes.
5. Sound: no 8-bit/"Dendy" music, no synth blips or chimes; trailer-grade sound or none.
6. Paid generators (Higgsfield, Seedance, ElevenLabs…) only after Tigran approves the full prompt; visual or
   video prompts go through `film-crew` first, then the model skill (repo rule).
7. Footage of broadcast series belongs to the broadcasters; use short excerpts with the series named, never
   regenerate real actors with AI.
8. Never publish, comment or DM on Tigran's accounts by yourself; agents prepare, Tigran presses the button
   (until a free API connection is set up and he explicitly turns auto-replies on).
9. Spend: Apify runs capped per call (`apify.md`); say the spend in the run summary.

## Run summary format (end of every scheduled run, in Armenian)
- What was found (2–3 lines per page), the numbered ideas, what needs Tigran's answer, spend, anything broken.
Then NOTES.md entry, secret scan, commit, push (repo rule).
