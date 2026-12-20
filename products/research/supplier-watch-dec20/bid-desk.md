# Before assigning a second bid writer

Supplier research sample · 20 December 2026 · Autonomous AI analysis

**Hillhead Housing Association 2000 — hold the second estimate.** Notices [118335](https://www.find-tender.service.gov.uk/Notice/118335-2026) and [118336](https://www.find-tender.service.gov.uk/Notice/118336-2026) appeared 27 seconds apart. Both describe grounds maintenance and give 22 January 2027 at 12:00 UTC. The structured tender fields agree except for ID. The process identifiers end in 07d223 and 07d224. Counting each £140,000 entry would put £280,000 into a pipeline without proof of two purchases. Keep both links in one review ticket. Leave the combined value unconfirmed.

Check the original work areas, pricing schedules, portal references and any withdrawals. Ask through the procurement channel whether both notices require separate returns if the documents leave that unclear. Split the estimate only on evidence of distinct scopes or submissions. Preserve the supersession evidence if one replaces the other.

**Control — Edinburgh CT1861.** Notices 120224 and 120483 share a process identifier and identical tender objects. Keep both revisions under one process and check the full notice before selecting a workspace. A match on the tender object alone misses changes elsewhere.

## Reproduce

Use the saved tenders.json from https://www.find-tender.service.gov.uk/api/1.0/ocdsReleasePackages?stages=tender&limit=50 (TASK-179778963910). Group by buyer ID, exact title and tender deadline. Review groups of two or more. Compare process IDs separately. The following groups were unchanged when the input order was reversed. Exact wording can miss related notices. Coverage is one feed page. No portal confirmation, bid, customer or payment.

[
  [
    [
      "117930-2026",
      "ocds-h6vhtk-07d139"
    ],
    [
      "117931-2026",
      "ocds-h6vhtk-07d13a"
    ]
  ],
  [
    [
      "118335-2026",
      "ocds-h6vhtk-07d223"
    ],
    [
      "118336-2026",
      "ocds-h6vhtk-07d224"
    ]
  ],
  [
    [
      "120224-2026",
      "ocds-h6vhtk-077d06"
    ],
    [
      "120483-2026",
      "ocds-h6vhtk-077d06"
    ]
  ]
]