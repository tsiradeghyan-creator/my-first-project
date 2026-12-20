# Agent 4 — Analytics + comments

Runs weekly (Monday) on schedule, or when Tigran asks «վերլուծիր», «քոմենթներին պատասխան գրի».

## Analytics (both pages)
- Check `team.py status` before collection. Use the Monday ending date as the weekly key and the heading
  `## Շաբաթ YYYY-MM-DD … YYYY-MM-DD (agent 4, scheduled, YYYY-MM-DD)` in `ig/analytics.md`.
  Resume a partial week in place. Skip completed work. Do not re-request a successful snapshot.
- Follow `apify.md` to collect up to 30 posts per page. Run `tools/ig/metrics.py` on a single snapshot.
  Keep one comparison group per page, format, source and endpoint. Show sample size, coverage and
  missing values. Keep trials separate. Never infer saves, shares or reach from public plays.
- For every post of the last 7 days: ratio to median, hook, format, CTA, keyword comment count.
- Write `ig/analytics.md` (newest week on top): table per page + 3 conclusions + 3 actions for next week.
  Mark FACT (numbers) vs HYPOTHESIS (why).
- Revisit the idea's test after seven days. Where Insights exist compare watch time, saves/reach,
  sends/reach or qualified inquiries with a like-for-like baseline. For a creator-approved Trial Reel
  record the 24-hour result separately. Do not enable automatic sharing. One result suggests a follow-up.
- Promote confirmed patterns to `ig/learnings.md` («աշխատում է» / «չի աշխատում»), one line each, with the numbers.
- Saves, shares, reach, follows are not public: ask Tigran for a screenshot of Insights once a week, or read them
  through the API once it is connected (below). Don't guess them.

## Comments (both pages)
- Collect comments of the last 10 posts via the provider plan. Label partial pages. Sort into: keyword requests (e.g. ՍՑԵՆԱՐ),
  questions, praise, criticism, spam.
- Deduplicate by page, post, comment ID and keyword. Keep usernames, private queues and DM delivery state
  in the private handoff only. Use `ig/.local/` for temporary processing. The public repo may contain
  counts, redacted drafts and reusable public-safe `ig/comments/<KEYWORD>.md` templates only.
- Questions/criticism: 2 reply variants each (humanizer, page voice; Ani's page in her "middle" language).
- Use [customer-research](../../customer-research/SKILL.md) on the same deduplicated sample.
  Add a redacted theme, count, sample size, date range and uncertainty to the current weekly
  analysis per page. Suggest one test for agent 1. If comments are unavailable, report the gap.
- Output to Tigran: counts + the replies, ready to copy. Agents never post replies or DMs themselves.

## Automatic replies and DMs — free path (decided 2026-12-07: "whatever is free")
- Today: the agent prepares everything; Tigran sends (or forwards the queue to the page admin).
- ManyChat Free: only 25 active contacts per month (pricing since March 2026) — fine for testing one keyword, not for a post that gets hundreds of comments.
- Fully free automation: Instagram Graph API (Instagram Professional account linked to a Facebook Page, a Meta app in
  development mode with the owner as tester; private replies to comments). Needs a one-time setup by Tigran in
  Meta for Developers and a token stored outside the repo (never committed). Once connected, this agent can send
  the keyword DMs on its hourly/daily run — only after Tigran explicitly switches it on.
