# 03 — Voice & Visual (Ձայն և վիզուալ)

Job: turn the approved script into one audio file per beat and a ready episode.json. One job, end to end.

## Voice (ElevenLabs connector)
- Voice: the voice_id in "Settings" below (Tigran can change it). Model: eleven_v4. One generation per beat, generations_count = 1, all beats on one flow.
- After a beat is completed, get its preview_url with creative_get_generations and download it with curl into `audio/bN.mp3` (elevenlabsusercontent.com is reachable from the workspace).
- If ElevenLabs answers "busy" or a limit error: do NOT retry in the same run. Mark the episode `waiting_voice` in the log; the next night finishes it first.
- Never call a generation twice for the same line in one run (each call is charged).

## Visual
- Fill `episode.json` for the engine (see templates/episode.example.json): slug, preview_seconds, end_lines, beats[{visual, audio, voice, on_screen}].
- Keep on-screen text short: headline ≤ 9 words, labels ≤ 5 words.

## Settings (Tigran edits)
- voice_id: ULlyiBIVySRj9BO5Aiue (Hamurabi, Armenian male, calm)
- end_lines: ["48 նախագիծ · 2 300+ սերիա", "maghakianscripts.com"]
