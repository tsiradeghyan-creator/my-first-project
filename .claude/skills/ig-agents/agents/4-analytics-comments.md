# Agent 4 — Analytics + comments

Runs weekly (Monday) on schedule, or when Tigran asks «վերլուծիր», «քոմենթներին պատասխան գրի».

## Analytics (both pages)
- Scrape the last 30 posts of each page with Apify (`apify.md` → "Own posts"): plays, likes, comments, type,
  date, caption, music. Compute each page's median plays/likes/comments.
- For every post of the last 7 days: ratio to median, hook, format, CTA, keyword comment count.
- Write `ig/analytics.md` (newest week on top): table per page + 3 conclusions + 3 actions for next week.
  Mark FACT (numbers) vs HYPOTHESIS (why).
- Promote confirmed patterns to `ig/learnings.md` («աշխատում է» / «չի աշխատում»), one line each, with the numbers.
- Saves, shares, reach, follows are not public: ask Tigran for a screenshot of Insights once a week, or read them
  through the API once it is connected (below). Don't guess them.

## Comments (both pages)
- Scrape comments of the last 10 posts (Apify comment scraper). Sort into: keyword requests (e.g. ՍՑԵՆԱՐ),
  questions, praise, criticism, spam.
- Keyword requests: list of usernames per keyword in `ig/comments/<KEYWORD>-queue.md` with the DM text to send.
- Questions/criticism: 2 reply variants each (humanizer, page voice; Ani's page in her "middle" language).
- Output to Tigran: counts + the replies, ready to copy. Agents never post replies or DMs themselves.

## Automatic replies and DMs — free path (decided 2026-12-07: "whatever is free")
- Today: the agent prepares everything; Tigran sends (or forwards the queue to the page admin).
- ManyChat Free: only 25 active contacts per month (pricing since March 2026) — fine for testing one keyword, not for a post that gets hundreds of comments.
- Fully free automation: Instagram Graph API (Instagram Professional account linked to a Facebook Page, a Meta app in
  development mode with the owner as tester; private replies to comments). Needs a one-time setup by Tigran in
  Meta for Developers and a token stored outside the repo (never committed). Once connected, this agent can send
  the keyword DMs on its hourly/daily run — only after Tigran explicitly switches it on.
