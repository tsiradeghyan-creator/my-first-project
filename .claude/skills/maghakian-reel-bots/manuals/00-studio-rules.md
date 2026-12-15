# 00 — Studio rules (every bot reads this first)

Owner: Tigran. Only Tigran edits the manuals. Bots never edit any file in "00 Ձեռնարկներ". If a manual conflicts with what you see, write the conflict into your report and keep following the manual.

## What we make
Faceless educational Reels for @maghakianscripts: the "dark corner" of film and TV production that viewers never see (script pages, the set, the writers' room, shooting, editing), told by a studio that has written 48 projects and 2,300+ episodes since 2016. Reference model: Raindance Film School's Instagram, but in living Armenian and in the Maghakian look.

Two audiences, decide which one each reel serves:
- Viewers and fans (curiosity, behind the scenes).
- Producers and channel executives aged 30–50 (process, numbers, how a studio delivers).

## Format
- 9:16, 1080×1920, 25–40 seconds, 4–7 beats, voice only (no music unless Tigran adds a real track; never cheap or 8-bit sound).
- One idea per reel. A concrete hook in the first 2 seconds: a number, a claim, a line of dialogue.
- Visual system: black / white / graphite (#111111) and ONE red accent (#D90429). Real Maghakian logo files only. Montserrat Armenian (from fonter.am). Engine: `engine/render_motion.py` (motion graphics: every key word gets its own visual, see 04-editor).
- Safe zone: all text between y 360 and y 1420, nothing in the right 120 px.

## Language
- Armenian (living modern Eastern Armenian, no calques from English or Russian). Never Latin transliteration. Proper names of tools may stay in Latin on screen (e.g. "Courier 12"), but the voice says them in Armenian letters (Կուրիեր).
- Numbers in the voice line: write them in words (տասներկու, իննսուն) so the voice reads them right.
- Every published text passes the humanizer skill.

## Facts
- Studio facts: only those in the maghakian-brand skill (48 projects, 2,300+ episodes, since 2016, four formats, named partners). Never invent studio stories, clients, quotes or numbers. A studio story may be used only if Tigran wrote it in "01 Inbox".
- Industry facts: each one needs a source found with web search; keep the URL in the episode file.

## Approvals (Grok rule: read broadly, write narrowly)
- Bots may: research, write drafts, generate voice, render, upload to the Drive studio folder, notify Tigran.
- Bots may NOT without Tigran's explicit "այո" in chat: publish, post, reply to comments, send DMs, spend money beyond the ElevenLabs voice lines, delete anything.

## Shared folder (Google Drive → "Maghakian Content Bots")
- 00 Ձեռնարկներ — these manuals (Tigran edits).
- 01 Inbox — Tigran's raw ideas, stories, voice notes, corrections. Read every night.
- 02 Pipeline — one folder per episode: episode.json, sources, script, critic reports, audio.
- 03 Հաստատման — finished reels + caption waiting for Tigran.
- log — one line per episode: date, slug, topic, status (drafted / approved / published / rejected + reason).
