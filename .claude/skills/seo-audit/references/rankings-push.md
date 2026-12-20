# Rankings Push

Use authorized Search Console reports to identify pages worth testing. Keep proposed edits separate from publishing.

## Find the candidates

From Search Console, pull query + page pairs for the trailing 28 days (compare with the previous period to filter out spikes):

| Bucket | Filter | Fix type |
|--------|--------|----------|
| **Striking distance** | Average position 8–20, impressions above a floor that fits the site (often 100+/month) | Content and links |
| **Weak click-through** | Position 1–5, CTR well below other pages at similar positions | Title and meta description |
| **Near the top** | Position 4–7 on a revenue query | Content, links, and featured-snippet format |

Check reporting anomalies, seasonality, brand and device mix before attributing a change. Prioritize qualified inquiries and business value. Use a sample floor appropriate to the site.

Check **cannibalization** before editing. Look for overlapping intent and evidence of competing destinations. Equivalent regional URLs, separate languages, redirects and multiple results for a query do not by themselves establish harmful competition.

## Diagnose against the top three

Inspect the top three results for the same language and market. Record differences as hypotheses about intent and quality.

- **Intent match.** They answer the question the searcher is asking; your page answers a neighboring one. A pricing query answered with a features page loses.
- **A missing section.** They cover a sub-question you skip. The People Also Ask box and the subheadings across the top results show what searchers expect.
- **Freshness.** Their facts, screenshots, or year are current and yours aren't.
- **Format.** They have the table, steps, or tool the query calls for.
- **Links.** They're linked from more, and stronger, pages, inside their site and out.

Where evidence is weak, report the gap and the additional checks needed.

## Make the smallest change that closes the gap

- **Answer the query in the first two sentences**, then expand.
- **Add the missing section**, not a rewrite of the whole page. Pages that already rank have signals worth keeping.
- **Put the query in the title and H1** if it reads naturally. If the title is already aligned, leave it.
- **Add internal links to the page** from your strongest related pages, with anchor text that describes the target. This is often the biggest single lever and the most neglected.
- **Refresh what's stale**: facts, screenshots, the year, broken links.
- **For weak click-through only**, change the title and meta description and nothing else, so the result is attributable. Patterns in [title-tags.md](title-tags.md).

Record the starting position, impressions, and CTR, then wait 3–4 weeks before judging or changing the page again. Rankings take time to settle after an edit, and stacked changes make it impossible to know what worked.

If two rounds show no improvement, pause further changes and reassess search intent, authority and measurement quality.

## Shipping a new page

A new page should launch with everything it needs to be found, so it doesn't spend months as an orphan:

- [ ] Internal links from at least three relevant existing pages, with descriptive anchors
- [ ] Unique title and meta description matching the target query
- [ ] One H1, aligned with the title
- [ ] Self-referencing canonical
- [ ] Added to the XML sitemap
- [ ] Structured data where the page type supports it
- [ ] Main content present in the server-rendered HTML, not only after JavaScript runs
- [ ] Indexable: no stray `noindex`, not blocked in robots.txt
- [ ] Linked to the right conversion path

Verify live output and inspect indexing evidence when available. An audit never authorizes submission. Repeated requests for indexing do not speed crawling.
