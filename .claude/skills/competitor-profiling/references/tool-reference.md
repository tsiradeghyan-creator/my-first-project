# Choosing comparable evidence

Use supplied material first. For general company research, consult accessible public
sources within the request. An available connector confers no spending permission.
Avoid automated crawls, paid lookups, signups and retries against blocked pages. When
evidence is unavailable, record the gap and proceed with the remaining sources.

## Instagram observations

The [coordinator guide](../../../../tools/ig/README.md#provider-reservations) controls
collection and fallback. Researchers consume an existing normalized snapshot only.

- `date` is the post date. `--as-of` is when the snapshot was observed. Both use Yerevan
  dates. Supply one row per post per source and endpoint. Resolve conflicting records
  with the coordinator before using a result.
- Read `counts.plays`, `medians.plays`, `outliers[].ratios.plays` and
  `outliers[].comments_per_like`. A null ratio indicates insufficient data or an
  unusable denominator. Only measured plays support a peer outlier claim.
- `recent` covers seven days for our own pages. Check comparable post ages. Public
  likes or plays cannot supply saves, reach, watch time or sales. If these matter,
  use approved private Insights or mark the outcome pending.
- No snapshot available? Use historical analytics with their actual date and sourced
  Hot or Rising entries from the last 14 days. If `radar.refresh_web` is true, rely on
  current dated public evidence from the coordinator or omit current trend claims.

## Company and product sources

| Question | Where to look | What to check |
|---|---|---|
| What is the offer? | Homepage, product pages | Exact headline, value proposition, audience signals, CTA |
| What does it cost? | Pricing, plan details | Currency, per-seat or usage unit, term, minimum, trial, limits, add-ons |
| What can it do? | Features, documentation, integrations | Supported workflows, availability by plan and limitations |
| Who is behind it? | About page, dated company announcements | Attributed facts about location, funding, team and mission |
| Who uses it? | Customer stories, customer-side announcements | Named deployment, date, scope, reported outcomes |
| What changed? | Changelog, release notes, dated pages | Actual release, beta or announcement, with date |
| What attracts attention? | Blog index, campaigns, supplied search reports | Topics, formats and publication frequency over a stated sample |
| What do buyers report? | Relevant public review sources such as G2 or Capterra | Date range, count, rating scale, recurring praise, objections and selection bias |

A customer logo is a claim. Look for a named deployment or customer confirmation.
Traffic estimates and backlinks cannot establish customer counts or market share.
A missing price may mean a required quote. Never treat a blank field as free.

## Interpreting supplied search reports

Record the provider, country, reporting period and domain scope. Compare a ranking
or authority score only within one provider. Keep estimated organic visits separate
from verified analytics. For keyword overlap, compare the same market and ranked
positions. For link strength, distinguish referring domains from individual links.
Describe an apparent search gap as a topic to validate against audience demand.
