# Apify for the IG agents — actors, inputs, caps

Account: Free plan, $5 platform credit per month, does not roll over (as of 2026-12). On 2026-12-07 the balance
was almost empty (~$0.06) until the monthly reset. If a run hits the limit, say so in the summary and fall back to
web tools; don't retry in a loop. Always pass `callOptions.maxTotalChargeUsd`.

Budget per month on Free: ideas runs 3×/week × 2 pages ≈ $3–3.5 at the caps below, analytics weekly ≈ $0.5.
If Tigran wants more peers or daily runs, the Starter plan is needed.

| Job | Actor | Input (essentials) | Cap |
|---|---|---|---|
| Peer reels (agent 1) | `apify/instagram-reel-scraper` | `username: [peers…]`, `resultsLimit: 8` per account, max 8 accounts per page | $0.15 per page per run |
| Own posts (agent 4) | `apify/instagram-scraper` | `directUrls: [page URL]`, `resultsType: "posts"`, `resultsLimit: 30` | $0.10 per page |
| Comments (agent 4) | `apify/instagram-comment-scraper` | `directUrls: [last 10 post URLs]`, `resultsLimit: 50` | $0.10 per page |
| One post / reel link | `apify/instagram-scraper` | `directUrls: [post URL]`, `resultsType: "posts"`, `resultsLimit: 1` | $0.03 |
| YouTube metadata/search | `streamers/youtube-scraper` | `searchQueries`, `maxResults: 12` | $0.06 |
| YouTube video file | `epctex/youtube-video-downloader` | `startUrls`, `quality: "720"`, `storageType: "apify"` — $0.00045 per second of video; full episodes are expensive, prefer trailers/anons | set per job |

Notes
- Records in a run's key-value store download through the MCP resource read of
  `https://api.apify.com/v2/key-value-stores/<id>/records/<key>`: it returns a signed URL; fetch that with curl.
- Instagram CDN links (`videoUrl`, `displayUrl`, `images[]`) download with plain curl from the cloud shell.
- Speech in a reel: download the video, transcribe locally with faster-whisper large-v3 (`language="hy"`);
  pass a numpy array, not the file path (PyAV in this image rejects `metadata_errors`).

## Fallback when Apify is over its limit (tested 2026-12-11)
The Firecrawl connector's Alexandria provider `scrapecreators` returns the same fields: `instagram/user-reels`
(`handle`, `trim: true`; 12 reels with play/like/comment counts) and `instagram/user-posts` (12 posts incl. carousels,
follower count, `video_url`). Billed about 1 Firecrawl credit per handle (8 handles = 8 credits on 2026-12-11; cache hits are free); run up to 10 handles in one
`alexandria_library_read` call, then read the retained result with the `firecrawl/bash` capability (jq) instead of
re-running. Spend log: 2026-12-14 ideas run 7 credits (6 user-reels + 1 user-posts); 2026-12-14 analytics run 22 credits (user-posts 3 pages × 2 handles = 6, `instagram/post-comments` first page × 16 posts = 16). Note: user-posts and user-reels return different play counts for the same reel; compare like with like.
- 2026-12-16 ideas run: Apify hard limit again and Firecrawl at 0 credits (HTTP 402, both Firecrawl connectors). Third fallback, not used: vidIQ `vidiq_ig_profile_reels` (12 reels per handle, 5 vidIQ credits per call) and `vidiq_instagram_tiktok_outlier_search` with `creatorHandles` (5 credits): paid, so only after Tigran says yes.
- 2026-12-18 ideas run: Apify still at its hard limit; Firecrawl works again on the `mcp__Firecrawl__` connector (the `firecrawl-mcp` one returned 401). 6 credits: user-reels ×5 (uralmoviepark, studiobinder, ac2.film, johnbucog, ani_maghaqia) + user-posts ×1 (maghakianscripts); bash reads of the retained result are free. Reel thumbnails (`display_uri`) download with curl and show caption-less covers (ac2.film's numbered «Microlearning» series).
