# Agent 1 — Trends + ideas

Runs on schedule (Mon/Wed/Fri morning, after trend-scout) or when Tigran asks for ideas.

## Inputs (read in this order)
1. `ig/learnings.md` — Tigran's past corrections for each page. These override everything below.
2. `pages/<page>.md` — goal, pillars, voice, peers, don'ts.
3. `memory/trends-radar.md` — only sourced Hot/Rising formats from the last 14 days. If status reports
   `refresh_web` (missing, empty or over two days old), check current dated public sources. A scout log
   alone is not evidence. If unavailable, label older owned evidence as historical and skip trend claims.
4. `ig/analytics.md` — which of OUR formats beat the page median, which failed.
5. `ig/<page>/board.md` — what is already proposed/approved, to avoid repeats.

## Research (per page)
- Apply [competitor-profiling](../../competitor-profiling/SKILL.md) to the existing peer sample.
  Reuse the measured groups below. Record one alternative explanation for a standout result.
- Use approved peers only. For unconfirmed lists, use the page's own evidence and the global radar.
  Follow `apify.md` for reservation and fallback. Run `tools/ig/metrics.py` on one normalized snapshot.
  Use its `outliers` (last 21 days, ≥2× that peer's comparable median, at least three measured plays).
  For every outlier note: hook (first line on screen / first spoken line), format, length, CTA, comments-to-likes ratio.
- Cite the post and observation date. A roundup suggests a test. Only measured plays qualify as an outlier.
  If a provider fails, use the remaining safe sources in `apify.md` and disclose the missing coverage.
- First run only: propose 5–8 extra peer accounts per page (Armenian and international) with one line why;
  write them into the board under «Առաջարկվող peer-եր» for Tigran to approve. Don't add them to the page file yourself.

## Ideas
- Use [content-strategy](../../content-strategy/SKILL.md) to rank candidates. Check agent 4's
  latest audience themes. Explain the top pick per page and how to test it with owned material.
- Target 5 distinct ideas per page per run. Check open and delivered items first, including the other page
  and night shift. Adapt an existing idea under its original ID. Leave missing slots open when evidence is thin.
  Prioritize one pick per page by audience fit, evidence, available material and time to produce. Each idea = one outlier pattern or trend × one pillar of OUR page × a real fact or
  real material we own. No idea without a source line.
- Mix: at least 2 reels, at least 1 carousel; one "safe" (proven format), one "bold".
- Each idea in the board, numbered with the page letter and date: `M-1207-1`, `A-1207-3`:
  - **Hook** (first 1.5 s, on-screen text, Armenian) — 2 variants
  - **Format** (reel with duration, usually 30–50 s / carousel N slides / story) and which engine (`reels/engines/...`)
  - **Why now** (the outlier or trend link + its numbers)
  - **Material** (which real footage/photos/facts; what Tigran must provide, e.g. Ani's script page)
  - **CTA** (save / send / keyword)
  - **Risk** (facts to verify, rights)
  - **Test** (one change, metric, comparable baseline and review window). Label a hypothesis explicitly.
- Submit the reviewed JSON via `team.py add` per the operating guide. Use the longer year-based IDs from 2027.
- Message to Tigran: the ideas list, short, numbered, plus «Պատասխանիր համարներով՝ ո՞րը հաստատում ես, ո՞րը՝ ոչ ու ինչու».

## When Tigran answers
- Confirm page and date from the actual conversation. Never resolve short answers against the latest board by default.
- Use `team.py move … approve` for explicit approvals, then hand that ID to agent 2.
- Use `team.py move … reject` with his public-safe reason to also record the lesson. Do not invent a reason.
  If none was given record «Պատճառը նշված չէ» and infer no rule.
- "Do it like X" → treat X as a reference: research it (Apify for social links) before writing.
