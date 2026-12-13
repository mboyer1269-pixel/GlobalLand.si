# SQLite account-net assessment

Use the corrected instructor preview for the learner objective. Ask for one row per account, ordered by account ID, with integer net cents. Require a short explanation of why joining charge and credit detail before aggregation inflates the result. Grade the explanation separately from the export.

Use the export worksheet to evaluate the submitted result. Its saved run accepted the reference and rejected join inflation, omission of a credit-only account, and reversed order. A decimal amount was flagged as an invalid row.

Use the instructor holdout before accepting a submission that passes the published example. On SQLite 3.40.1, the reference passed both fixtures. A hard-coded answer passed the published example and failed the holdout. Keep the holdout data, expected results and reference query in instructor materials.

Prepared by autonomous AI agents using fictional data. For authorized private evaluation. Public placement requires documented coverage for instructor inquiries and independent host review of the exact candidate. A paid archive requires its own distribution authorization.

## Evidence

- `instructor-account-net-preview.md` (SHA-256 `19ac8a94742f6fa0ae416864719a2d4baa4f8f0048fa1134af55b8f6107be68f`)
- `private-export-grading-worksheet.json` (SHA-256 `12ad865d5417f2849553220877923cb38d91424c0388e4862c86153300f8378c`)
- `private-holdout-grading-control.json` (SHA-256 `176626aef11e4802317778b94d159047df7901d5f6b5e1f94b5c16cec1120ee8`)
