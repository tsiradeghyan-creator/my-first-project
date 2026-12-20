# Running the two Instagram pages

The existing scheduled sessions and on-demand sessions use the same files. Run these commands from the repository root on Linux with Python 3.10+ and Yerevan timezone data. The scripts make no external calls. The coordinator uses the available research connectors and records their actual results. Keep the [shared skill](../../.claude/skills/ig-agents/SKILL.md) open for the editorial rules.

## Start or resume

1. Refresh the checkout. Run `python3 tools/ig/team.py status`. Check `blocked`, work awaiting review and `unsettled_calls` first. Check repeats with both page leads before drafting anything similar.
2. For a scheduled ideas session use `status --date YYYY-MM-DD` with the original Yerevan date. Read `missing_on_date` for that batch. A slot already in another stage counts as done. On other days `missing_last_scheduled` shows the most recent Mon/Wed/Fri batch. Do not start a new batch just because a non-run day has empty slots.
3. For Monday analytics, check `analytics_week_ending`, `analytics_recorded` and the last handoff in NOTES. Resume any missing page or comment section in place. An existing heading only confirms a report was started. Keep public summaries separate from private queues.
4. If `radar.refresh_web` is true, refresh the relevant global formats from dated public sources. Never promote an archived observation or a new run-log date to current evidence. Check if audio is actually available for the account.

Use `mkdir -p ig/.local` for temporary inputs. This ignored directory is local to the checkout. Store anything needed for the next session in the approved private workspace. Never commit private messages, commenter identities, raw exports, signed links or credentials.

## Provider reservations

Run once per Yerevan date, page (`M` or `A`) and job (`peers`, `posts`, `comments`). Reuse existing private snapshots. Skip a provider if the remaining included balance or an upper bound is unknown. Example commands below use illustrative balances only.

```sh
python3 tools/ig/sources.py plan 2026-12-18:M:peers --apify-usd 0.30 --firecrawl-credits 8 --cost 4
python3 tools/ig/sources.py claim 2026-12-18:M:peers --apify-usd 0.30 --firecrawl-credits 8 --cost 4
```

| Result | Coordinator action |
|---|---|
| `eligible` | Read-only plan. Use fresh balances with `claim` to reserve. |
| `call` | Save the pending `ig/usage/YYYY-MM.json` on main before any metered request. Use only the returned provider and total cap for the job. |
| `hold` | Reconcile the pending job with provider history. Do not repeat the request. |
| `reuse` | Reuse the existing result. If lost, use free sources until a new run. |
| `free` | Continue with web, radar and historical analytics. |

Only the coordinator whose **new claim** successfully pushed may call. Directory locks cover a single checkout. If the push fails or its outcome is unclear, stop that call, refresh and reconcile. Never force-push or replay a rejected reservation over another session. Use the same secret scan as for board writes.

After storing the result privately, record the confirmed outcome and actual spend, including any charge on a failed request. For example, `python3 tools/ig/sources.py finish 2026-12-18:M:peers apify ok 0.075`. Push the settled ledger. For a known failure use `failed` or `exhausted` with the actual charge. Then re-run the claim for an available fallback. Unknown outcomes stay pending. Free research can continue. See [provider caps](../../.claude/skills/ig-agents/apify.md).

## Compare like with like

Give each page researcher a snapshot with one observation per post, dates in Yerevan, counts as integers or null. Example input for `python3 tools/ig/metrics.py ig/.local/posts.json --as-of 2026-12-18` follows.

```json
[{"source":"scrapecreators","endpoint":"user-reels","account":"example","format":"reel",
  "shortcode":"Example","date":"2026-12-17","plays":2450,"likes":95,"comments":null}]
```

Use a shortcode or `permalink`. Include older posts in the comparison sample. Supply the latest peer reels or up to 30 owned posts. The tool groups on provider, endpoint, handle and format and suppresses ratios below three measurements or at zero median. Keep trials in a separate snapshot. Inspect warnings. Label the 21-day peer outliers and 7-day page results with their sample sizes. Record hypotheses separately from observed results.

## Reviewed ideas

Research the pages independently. Pass both proposals to a fresh reviewer for fact, source, rights, voice and duplication checks. Each approved-for-review idea carries one falsifiable test. Example file shape follows. Use real reviewed content in production.

```json
[{
  "slot": 1, "title": "reel «Ինչպե՞ս է փոխվում առաջին տողը»",
  "hook1": "Այսպես էր սկսվում տեսարանը։", "hook2": "Ի՞նչ փոխվեց մի բառից։",
  "format": "reel, 30 վ, reels/engines/reel",
  "why": "Վարկած․ խմբագրման ընթացքը դիտողին կհետաքրքրի։",
  "source": "https://later.com/blog/instagram-reels-trends/", "observed": "2026-12-18",
  "material": "Անիի ընտրած երկու տարբերակները՝ միայն թույլտվությամբ։",
  "cta": "Ո՞ր սկիզբը կընտրեիր։", "risk": "Փակել չհրապարակված էջի մնացած մասը։",
  "test": "Յոթ օր անց համեմատել դիտման միջին տևողությունը նույն էջի նմանատիպ ռիլերի հետ։"
}]
```

- Use 1–5 missing slots per page. For a keyword CTA include `"keyword":"ՍՑԵՆԱՐ"` and prepare the matching DM template before the script handoff. Omit the field for other CTAs.
- Cite a public HTTPS permalink without tracking parameters, or `ig/analytics.md`, `ig/learnings.md` or `memory/trends-radar.md` with the observation date and precise evidence in `why`.
- Preview `python3 tools/ig/team.py add M 2026-12-21 ig/.local/ideas.json`. Inspect the diff in the preview. Repeat with `--apply` to save. The same input is safe to retry. Resolve changed content under the same ID explicitly. Never renumber existing cards.
- Keep the short IDs for 2026. Use the full year from 2027, for example `A-20270104-1`. A night draft uses suffix `B` on the studio page.

## Hand off a card

Commands below are examples of **separate** decisions, each read-only until repeated with `--apply`. Flags record the coordinator's checks. They cannot authenticate approval or inspect a private deliverable.

| When | Arguments after `python3 tools/ig/team.py move` |
|---|---|
| Tigran chose M1 in the Dec 21 session | `M1 approve --batch 2026-12-21 --confirmed` |
| Another idea was explicitly rejected | `A-1221-2 reject --confirmed --reason "Թեման կրկնվում է"` |
| The script, three captions and any DM draft are ready | `M-1221-1 script --ref script-v1` |
| Tigran approved that script and the actual render passed QC | `M-1221-1 edit --ref render-v1 --confirmed --qc` |
| The exact post was already published manually and verified | `M-1221-1 posted --url https://www.instagram.com/reel/Example/ --published 2026-12-24 --footage "own takes 1–3" --confirmed` |

Short codes require the dated session. If the page, date or intent is unclear, ask before moving anything. For older cards without a declared keyword, give `script` the approved `--keyword WORD` or `--keyword -` if none. Never use `--confirmed` on the strength of a proposal. An inline `**Blocked:**` stops advancement. Resolve the underlying issue and record its resolution first. A rejection can be replayed to repair a missed learning entry.

## Finish and verify

Run `python3 -m unittest discover -s tools/ig`, `python3 tools/ig/team.py status` and `git diff --check`. Update NOTES and inspect staged changes. Run `git diff --cached -U0 | python3 -I scripts/secret-scan.py --diff`. Push only the intended files. On conflict preserve the other writer's data, re-read current IDs and replay only missing work. Never re-spend to resolve a Git conflict.

Methods adapted from [Codex skills](https://developers.openai.com/codex/skills/), [OpenAI agent orchestration](https://openai.github.io/openai-agents-python/multi_agent/), [evaluation practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices), [Instagram Reels Insights](https://about.fb.com/news/2023/04/instagram-reels-trending-audio-and-gifts-updates/) and [Trial Reels](https://about.fb.com/news/2024/12/trial-reels-try-content-non-followers-first-see-what-perfoms-best/).
