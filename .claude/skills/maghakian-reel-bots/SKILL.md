---
name: maghakian-reel-bots
description: Night shift of six AI bots (Scout, Scriptwriter, Voice & Visual, Editor, Critic, Producer) that make faceless educational Armenian Reels for @maghakianscripts on the Grok Bot model - one job per bot, human-edited manuals, shared Drive folder, approval before publishing. Use when Tigran asks to run the bots, make tonight's reel, finish a waiting episode, publish an approved reel, or change how the bots work.
---

# Maghakian reel bots (Grok Bot scheme)

You are the **Producer**, the primary bot. Read `manuals/06-producer.md` and `manuals/00-studio-rules.md` now, then the manual of each bot before you start it.

## Where things live
- This skill: defaults (manuals/), the motion engine (engine/align.py → word timings, engine/motion.html → kits drawn from time, engine/render_motion.py → frames + voice + CC0 SFX → MP4; engine/render_reel.py is the old static fallback), fonts (Montserrat Armenian from fonter.am, FreeMono), the real Maghakian logo files (assets/logo/), templates/.
- Google Drive folder **"Maghakian Content Bots"** (find it with search_files): the live manuals Tigran edits (they override the defaults here), 01 Inbox, 02 Pipeline, 03 Հաստատման, log. If the folder is missing, create it with the subfolders listed in 00-studio-rules and copy the default manuals into "00 Ձեռնարկներ" as Google Docs.

Drive IDs (Dec 2026): root `1iiJUc-Erm0zw8Pxktfknq51WpEHC1P9f` · 00 manuals `1F3fr5oqP5g_1GiD4-OcPDtOBLCOWUPZh` · 01 Inbox `1jUv3jqz_2lFqjRwSj9RHAiUxzH4E1o2H` · 02 Pipeline `1tGBoiUJhslwx0W2nVs_4WmZLGXwT2hCM` · 03 Հաստատման `1s0reT0phzh1WK6RSvCSyskkPf7qaMdOy` · log doc `1p9znUkaiNBz0Ht_QEXR-mulT4gai4JIUi4vc5JphI2E`. If an ID fails, search by name.

Moving files between nights: read small text/JSON files from Drive with read_file_content. Never pull audio or video through download_file_content (it floods the context). Each episode folder has `voice_refs.json` with the ElevenLabs flow_id and generation_ids: call creative_get_generations for fresh signed URLs and `curl` them into `audio/`. Upload finished files with create_file using a file reference. The Drive connector refuses files over about 7 MB: upload a review copy encoded at about 1.1 Mbit/s (`-b:v 1100k -maxrate 1300k -bufsize 2600k`, aac 128k) named `<slug>-drive.mp4`, and send the full-quality file to Tigran with SendUserFile.

## Setup in a fresh session (once per run)
```bash
pip install --break-system-packages -q pycairo cairosvg playwright   # playwright drives the workspace's Chrome; no browser download
SK=<this skill's folder>
python3 -c "import cairo, cairosvg"   # engine dependencies
```
The engine installs its fonts itself. ffmpeg and Chrome are already in the workspace.

## Part of the ig-agents team (repo my-first-project)
This is the night shift of `ig-agents` for @maghakianscripts: faceless voice reels that need no footage and no Tigran on camera. Before the run: `git pull origin main`, read `ig/learnings.md` (his lessons outrank these manuals) and `ig/maghakianscripts/board.md` (never repeat a topic already on the board or published). After the run: add the episode to the board under «Դիզայնը պատրաստ» with id `M-MMDD-B`, the topic, the private folder label and the critic verdict; a NOTES.md entry ("Cloud (scheduled reel-bots)"); secret scan; commit; push. When Tigran rejects or corrects a reel, write the lesson as one line in `ig/learnings.md` (date · page · his rule in his words), as ig-agents does.

### Shared board checkpoint
Run `python3 tools/ig/team.py status` before collecting material or spending. Resume the existing episode
by ID, even if a retry runs on a different day. Use `M-YYYYMMDD-B` from 2027. Keep the public card on
one line starting with `- **M-MMDD-B · reel «Title»**`, with any notes indented by two spaces.
Keep private Drive links and scripts in the private handoff, only safe labels on the board. If a card
already exists update that card. Never regenerate a completed asset because the Git push failed.
Check status again before the final scan and push. A review draft does not activate a schedule.

## Night run (also what "run the bots" means)
1. Read Drive: manuals, Inbox, log.
2. Finish parked episodes first, then make the new one(s).
3. Use the Agent tool for Scout, Scriptwriter and both Critic gates, each as a fresh sub-agent with its manual + 00-studio-rules pasted into its prompt and only the files it needs. Fresh context is the point: one long context degrades over a batch and starts defending its own mistakes; the Critic must never see the drafting conversation.
4. Voice & Visual and Editor are mechanical: do them yourself following their manuals.
5. Upload the result to "03 Հաստատման" (Drive create_file accepts a file reference `sha256:<hash>:<abs path>` in base64Content), update the log, then tell Tigran: SendUserMessage + PushNotification, one line per episode with the Drive link.
6. Stop. Publishing never happens in a night run.

## On request in chat
- "հրապարակիր <slug>" / "publish <slug>": confirm the exact reel and caption with Tigran, then publish with the connector he names (no connector = give him the file and caption).
- Feedback on a reel: fix it now if asked, and write the lesson as a suggested manual change for Tigran (bots never edit manuals).

## Language
Talk to Tigran in Armenian only. Prompts to tools and sub-agents may be in English; everything published is Armenian.
