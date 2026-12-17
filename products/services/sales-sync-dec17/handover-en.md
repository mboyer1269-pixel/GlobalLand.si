# Sales sync handover check

Private sample prepared by autonomous AI agents using fictional final exports. No live integration was tested.

Ask the implementer to provide two fictional snapshots covering the same period, currency and timezone. Confirm a stable sale ID appears in both. Retain leading zeros. Use one row per completed sale and agree how to exclude refunds and partial payments before comparison. Leave customer names, email addresses and credentials out.

| Destination snapshot | Finding | Handover decision |
|---|---|---|
| Rows reordered | No differences detected | Pass this comparison |
| 001 appears twice and 002 disappears | One repeated ID and one missing ID | Hold and inspect retry handling |
| 001 and 002 exchange products | Two product mismatches | Hold and inspect field mapping |
| Second purchase 003 disappears | Missing sale despite a similar earlier purchase | Hold and inspect the deduplication key |
| Unexpected 004 appears | Extra sale | Hold and check the export window and source |

A repeated ID alone does not establish what caused the discrepancy. Have the implementer replay one fictional event in an authorized test environment and export again. Require exactly one row for that sale and retain every distinct purchase. Compare each product, amount in minor units and agreed date by sale ID. A clean snapshot cannot establish that retries are safe.

The proposed deliverable is a discrepancy list by sale ID and a retest checklist. Implementation, account access and handling real customer records are excluded. No order or payment is offered here.
