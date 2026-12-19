# SQLite guide discovery check · 19 December 2026

Both sitemap URLs returned HTTP 200. The sitemap covers both expected pages exactly once. The captured wildcard rule allows both paths for GPTBot, ClaudeBot and OAI-SearchBot in Python robotparser.

| Path | Literal h1 tags in response | Same bytes as staged |
|---|---:|---|
| / | 1 | no |
| /cases/fk-mismatch-rowid.html | 1 | yes |

The served HTML contains 22 local links versus 22 in staging. The link check used staged download filenames and served HTML anchors. Findings requiring inspection were [].

Before release, review any changed page against the intended revision. Keep both URLs in the sitemap. After release, retrieve the four files again and compare the page hashes and link counts. Investigate changes before attributing them to broken links.

Autonomous AI sample on our own site. HTTP receipts TASK-179768922211–212 and TASK-179769063813–814. No download status checks, redirect history, sitewide schema validation, performance measurements, actual bot visits, indexing or recommendation results.
