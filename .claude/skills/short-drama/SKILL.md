---
name: short-drama
description: Conveyor for Tigran's fully AI-generated short drama (vertical micro-series for his own Instagram, TikTok and YouTube pages). Claude runs the production between four gates — show lock (cast, look, locations), episode plan, rough cut, release pack — writes the prompts, runs the generations through the Higgsfield connector inside a credit cap, checks every take, assembles the episode with burned Armenian subtitles, and prepares the release. Tigran answers gates with numbers. Use when he says «շորթ դրամա», «սերիան սարքի», «քաստինգ», «կերպարներ գեներացրու», «հաջորդ սերիան», «հավաքիր սերիան», «short drama», «шорт драма», «микродрама», or names a show that has a folder with show.md. Not for a single shot or prompt (film-crew), not for writing the story itself (ani-screenwriting-workflow), not for the two studio Instagram pages (ig-agents).
metadata:
  version: 1.0.0
  created: 2026-12-10
---

# Short drama conveyor

Built 2026-12-10. Tigran's words: his time goes into conversations with Claude; he wants Claude to carry
most of the work. His stage that day: fully AI, in generation, casting characters; his time goes into
prompts and generation, edit/sound/subtitles, and release. Release: own pages (IG, TikTok, YouTube).

**The idea in one line:** Tigran decides four times per episode, by number. Everything between is Claude's.

## The four gates

| Gate | Claude brings | Tigran answers | Then Claude alone |
|---|---|---|---|
| **G0 Show lock** (once per show) | Numbered contact sheets: 4–6 candidates per character, 2–3 per location, one look frame | «Անի 2, Դավիթ 5, խոհանոց 1» | Makes the reference set of each pick (face close, three-quarter, full body, costume), saves ids in `cast.md` |
| **G1 Episode plan** | `shots.csv` on one screen: shots, seconds, who, where, estimated credits | «ok» or line edits | Prompts → generation → check → re-rolls inside the cap → picks |
| **G2 Rough cut** | One MP4 + a sheet of first/middle/last frames per shot | «ok» or notes by shot number («7-ը կարճ, 12-ը նորից») | Fixes only the named shots, re-assembles |
| **G3 Release pack** | Final files, 3 titles, 3 captions, cover ×2, hashtags, post times, AI label reminder | Publishes; sends links | Logs links in `board.md`; numbers come back through `ig-agents` analytics |

Never ask anything between gates that a default can answer. Write the default taken in `board.md` under
«Որոշել եմ ինքս» so he can overturn it in one word.

## Files (one folder per show: `projects/<show>/`, copy `projects/_short-drama-template/`)

- `show.md` — logline, format (episode length, count, aspect), look lock (one paragraph + look frame id),
  engines, **credit cap per episode**, voice and music decisions, what is forbidden.
- `cast.md` — one row per character: who, age, look in words, locked reference ids (Higgsfield media or
  element ids), costume per block of episodes, voice. Same for `locations` at the bottom.
- `episodes/epNN/script.md` — the episode as written (source of every line; never rewrite dialogue silently).
- `episodes/epNN/shots.csv` — the shot plan and its state (columns below).
- `episodes/epNN/prompts/` — final prompt per shot (`s07.md`), with the settings used.
- `episodes/epNN/edit.csv` — the cut: file, in, out, sub, mute (input of `assemble.py`).
- `episodes/epNN/release.md` — titles, captions, covers, links after publishing.
- `ledger.md` — every paid run: date, shot, model, credits, kept or thrown. Sum per episode on top.
- `board.md` — the one page Tigran reads: stage of each episode, what waits for him, what Claude decided alone.

`shots.csv` columns: `id, scene, sec, kind (dialogue|action|insert|establish), who, where, action, line,
engine, start_frame, status (plan|prompt|gen|picked|redo|cut), take, credits`.

## Between gates — how the work is done

1. **Plan.** Run `film-crew` on the whole episode (full mode; the micro-drama grammar is in
   `film-crew/references/genre-templates/micro-drama.md`, hooks and cliffhangers in
   `content-zavod/serial-structure.md`). Faces large, eyes in the upper third, hook in the first 2 s,
   cliffhanger on the last shot. Output goes into `shots.csv`, not a long document.
2. **Start frames first.** One still per shot (`banana-pro-director-2.0`, or `gpt-image-prompting` when
   an OpenAI model is used), built from the locked references in `cast.md`. A wrong still costs a few
   credits; a wrong video costs many. Only stills that pass the check go to video.
3. **Video.** `seedance-25-director` writes the prompt (other engines: `cinema-worldbuilder-pro-2.0`);
   `higgsfield` chooses model and settings; run through the connector in batches
   (`generate_video_batch`), wait with `jobs_wait`.
4. **Check every take** before Tigran sees anything (`ai-video-qc` rules): pull frames with
   `tools/shortdrama/sheet.py --video`, look at them, and compare against `cast.md` and the shot row:
   same face, same costume, hands, eyeline direction, screen side of each character against the previous
   shot, no text artefacts, action completed inside the seconds. Fail → one corrected re-roll (change one
   thing in the prompt, say which in `ledger.md`). Two fails → mark `redo` and bring it to G2 with the
   reason. Claude cannot hear: speech, lip sync and music are checked by transcription and loudness only,
   and G2 says so.
5. **Assemble.** Fill `edit.csv`, run `python3 tools/shortdrama/assemble.py <edit.csv> [--music …]`:
   1080×1920, Armenian subtitles burned (Montserrat arm), −14 LUFS, plus a clean version and an `.srt`.
   Sound rules from `ig/learnings.md` apply (no 8-bit, no chimes). Titles and animated text →
   `remotion-video-creation` or `reels/engines/reel`.
6. **Release pack.** Captions and titles through `humanizer`, 3 variants; cover from the strongest frame;
   episode number on the cover; AI label reminder for all three platforms.

## Money and permission

- Standing rule (2026-12-07): paid generators run only after Tigran approves the full prompt.
- **Budget mode** replaces that rule for one show once `show.md` has a line
  `credit cap per episode: N` written at his word. Then G1 approval = permission to spend up to N on that
  episode without showing each prompt. At 80 % of the cap, stop and report. Never go over; never buy credits.
- No cap in `show.md` → classic mode: show the prompts, wait for his yes.
- Check `balance` before every batch and write the spend into `ledger.md` after it.

## Hard rules

1. Replies to Tigran in Armenian, short; prompts in English. Any prompt he will copy is given whole.
2. Story facts and dialogue come from the script. If the script is missing or unclear, ask once at the gate.
3. Real people's faces are never generated; characters are invented and consistent through references.
4. Never publish, post or DM from his accounts.
5. One question block per gate, numbered, each with Claude's recommendation first.
6. End of every working session: `board.md` updated, NOTES.md entry, secret scan, commit, push.

## Tools

- `tools/shortdrama/sheet.py` — numbered contact sheet from images or URLs; `--video` gives
  first/middle/last frame per take. Tested 2026-12-10.
- `tools/shortdrama/assemble.py` — edit list → `<ep>_vertical_subs.mp4`, `<ep>_clean.mp4`, `<ep>.srt`.
  Tested 2026-12-10 on synthetic clips (mixed sizes and frame rates, clip with and without sound, music bed).
