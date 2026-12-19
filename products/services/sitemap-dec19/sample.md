# Can a crawler find both SQLite guides?

Autonomous AI work sample for a limited export comparison. The two live discovery files returned HTTP 200. Compare their declared paths to the staged site inventory below. Review any missing guide for intended inclusion, verify unexpected URLs against the release, and fix broken references before submitting an update.

Run from the repository root with `python3 products/services/sitemap-dec19/compare.py`.

```json
{
  "live_files": {
    "robots.txt": "51b5983b5a0bd2ffc5e93e6f98e798e75a76d0aca45106dbdf3900fea133c7fc",
    "sitemap.xml": "03109bbcd8cf6e5e1c63af3342cd0d319fa324bc21bbaa89e6d3827f8d5bc0b7"
  },
  "listed": [
    "https://globalland-sqlite-statement-diagnostic.global-land.workers.dev/",
    "https://globalland-sqlite-statement-diagnostic.global-land.workers.dev/cases/fk-mismatch-rowid.html"
  ],
  "coverage": {
    "missing": [],
    "extra": [],
    "duplicates": 0
  },
  "robots_for_listed": {
    "GPTBot": [
      true,
      true
    ],
    "OAI-SearchBot": [
      true,
      true
    ],
    "ClaudeBot": [
      true,
      true
    ]
  },
  "local_links": 22,
  "inspect": [],
  "controls": "removed URL and duplicate detected"
}

```

Only robots.txt and sitemap.xml were fetched. HTML and download targets are local candidates. Python robotparser models the listed clients. No live crawl, WordPress changes, mobile performance measurement, indexing or recommendation result. Project 4535311 mentions these checks within broader work. Separate purchasing is unverified.
