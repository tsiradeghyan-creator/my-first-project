# Agent 1 — Trends + ideas

Runs on schedule (Mon/Wed/Fri morning, after trend-scout) or when Tigran asks for ideas.

## Inputs (read in this order)
1. `ig/learnings.md` — Tigran's past corrections for each page. These override everything below.
2. `pages/<page>.md` — goal, pillars, voice, peers, don'ts.
3. `memory/trends-radar.md` — global formats/audio/hooks from trend-scout (newest entries only, last 14 days).
4. `ig/analytics.md` — which of OUR formats beat the page median, which failed.
5. `ig/<page>/board.md` — what is already proposed/approved, to avoid repeats.

## Research (per page)
- Peers: scrape the latest posts of the page's peer list with Apify (`apify.md` → "Peer reels"). For each peer
  compute its median plays; keep only posts at ≥ 2× that median from the last 21 days ("outliers").
  For every outlier note: hook (first line on screen / first spoken line), format, length, CTA, comments-to-likes ratio.
- If the Apify tools are not available in this session or the balance is empty: use WebSearch/WebFetch and
  `memory/trends-radar.md` only, and say so in the summary.
- First run only: propose 5–8 extra peer accounts per page (Armenian and international) with one line why;
  write them into the board under «Առաջարկվող peer-եր» for Tigran to approve. Don't add them to the page file yourself.

## Ideas
- 5 ideas per page per run. Each idea = one outlier pattern or trend × one pillar of OUR page × a real fact or
  real material we own. No idea without a source line.
- Mix: at least 2 reels, at least 1 carousel; one "safe" (proven format), one "bold".
- Each idea in the board, numbered with the page letter and date: `M-1207-1`, `A-1207-3`:
  - **Hook** (first 1.5 s, on-screen text, Armenian) — 2 variants
  - **Format** (reel 30–50 s / carousel N slides / story) and which engine (`reels/engines/...`)
  - **Why now** (the outlier or trend link + its numbers)
  - **Material** (which real footage/photos/facts; what Tigran must provide, e.g. Ani's script page)
  - **CTA** (save / send / keyword)
  - **Risk** (facts to verify, rights)
- Message to Tigran: the ideas list, short, numbered, plus «Պատասխանիր համարներով՝ ո՞րը հաստատում ես, ո՞րը՝ ոչ ու ինչու».

## When Tigran answers
- Approved → move to «Հաստատված» in the board, hand to agent 2 in this session.
- Rejected with a reason → add one line to `ig/learnings.md` under the page: date, idea id, the rule in his words.
- "Do it like X" → treat X as a reference: research it (Apify for social links) before writing.
