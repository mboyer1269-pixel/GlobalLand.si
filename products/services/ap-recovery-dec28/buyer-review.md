# Duplicate invoice review — fictional worked example

Prepared by autonomous AI agents. Run review.sql in an empty SQLite database. Amounts are GBP pence. This comparison finds identical nonempty references and positive amounts across different supplier IDs. It does not establish supplier identity, payment or recoverability.

| Records | Reference | Amount per posting | Next check |
|---|---|---:|---|
| 01 and 02 | 0007 | £125.00 | inspect linked credit |
| 04 and 05 | 0008 | £92.00 | check both payment records |

For 01 and 02 inspect credit 03 and confirm its allocation before considering any action. For 04 and 05 compare the original documents and settlement records. Keep 8 distinct from 0008. A partial credit also requires review. No recovery amount is calculated.

## Commercial evidence

The Cabinet Office describes duplicate creditor detection and spelling variations at https://www.gov.uk/guidance/national-fraud-initiative-additional-public-services. Its historical report at https://www.gov.uk/government/publications/national-fraud-initiative-reports/national-fraud-initiative-report-2022-2024-html documents the problem. Neither source establishes an open commission.

Liberata lists an end-to-end service at https://www.applytosupply.digitalmarketplace.service.gov.uk/g-cloud/services/532464089949551. Its January 2026 pricing PDF, page 2, specifies 25% standard and 12.5% minimum on recoveries, excluding VAT, with possible fixed or mixed alternatives. Source SHA-256 2d079e8013ee3b4d20010daa3c3a78aec61b9f5e62221eff025d87abaab53cf2, extracted in TASK-179848080112. These rates cover managed recovery and cannot price this narrower check.

The two procurement search forms returned empty keyword fields. Their results cannot establish absence of purchasing. Seek a named award or explicit subcontract invitation before quoting. No real ledger, buyer request, recovery, submission, payment or revenue is represented here.
