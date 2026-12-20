# International SEO

## Audit checklist

Compare equivalent pages per locale. A home page alone cannot reveal broken translations of project and service pages. Record the requested URL, each redirect, final status, declared canonical, language, alternates, indexability controls and any Google-selected canonical available from Search Console.

### Hreflang

- Inspect HTML head links, HTTP Link headers or XML sitemap alternates. One supported method can suffice. Multiple methods should agree.
- Verify fully qualified URLs, valid language and optional region codes, one destination per code, self-reference and reciprocal links. Test the actual paired URLs. Identify the specific broken pairs.
- For Maghakian Scripts compare `hy-AM`, `en`, `ru` and the intended Armenian fallback. An `x-default` fallback is optional. Check that each project or service points to its equivalents, including the current language.
- Validate response and indexability signals on the intended language targets. A broken pair warrants investigation. Other reciprocal relationships may still work.

See [Google's localized versions guide](https://developers.google.com/search/docs/specialty/international/localized-versions).

### Canonicals and pagination

- Distinct translations normally use self-referencing canonicals, including an Armenian root with no language prefix. Avoid pointing all translations or deep pages to one homepage.
- For substantially equivalent regional copies in the same language, evaluate a preferred canonical with consistent hreflang. Compare visible content and local differences before recommending consolidation.
- Give distinct paginated pages their own URLs and canonicals. Test links to subsequent pages.
- Compare declared signals with actual URL Inspection evidence. Canonical tags express a preference. Independent indexing of each regional URL is uncertain.

See [multi-regional sites](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites), [duplicate URLs](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls) and [pagination](https://developers.google.com/search/docs/specialty/ecommerce/pagination-and-incremental-page-loading).

### Sitemaps and paths

- Count unique canonical destinations separately from language annotations. Compare each URL against the intended scheme, host, path, trailing slash and language. If using sitemap hreflang, check the XHTML namespace and self plus reciprocal alternates.
- Check the deployed sitemap and robots reference. Report Search Console submission status only when verified. Keep previews and retired hosts out of primary totals.
- Test language navigation from a deep page. Each translation should remain reachable without requiring location, cookies or an Accept-Language header. Check for forced redirects.

See [sitemaps](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap) and [locale-adaptive pages](https://developers.google.com/search/docs/specialty/international/locale-adaptive-pages).

### Content quality

Compare titles, headings, main text, contact paths and localized facts. Flag untranslated boilerplate or swapped city names when they diminish usefulness. Preserve intentional original-language excerpts and proper names. Verify studio claims against approved source material. Assess demand and quality before proposing new versions. Compare performance by page, locale, device, market and equivalent time window where the data permits.
