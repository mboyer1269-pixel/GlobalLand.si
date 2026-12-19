# Can a lot filter omit a signed contract?

This one UK housing technology notice contains one dated active contract. Excluding cancelled lots before matching would retain zero rows. Retain the record with a review flag and verify its status with the buyer before aggregating. The reported GBP 406,605.60 is a contract value. Actual spending, tax treatment, subsequent changes and the reason for the discrepancy are outside this extract.

Source: https://www.find-tender.service.gov.uk/api/1.0/ocdsReleasePackages/105970-2026?limit=100&updatedTo=2026-12-18T11:01:51
Saved JSON SHA-256 1b1284c75174c09009a1e3544c28f4a10410a995522655a7bd57e69cd946de29

One row per contract in this single release. ocid identifies the procedure and release_id identifies the publication. contract_id links via award_id to the award and its single related lot_id. Each status comes directly from its named object. signed_at is dateSigned and released_at is publication time, preserved with offsets. currency and reported_value come from contract.value. review_flag is 1 for an active contract linked to a cancelled lot and 0 otherwise. Duplicate object IDs, broken links or multiple related lots stop this example. The notice was selected because of its discrepancy. No population estimate is supported.

Reproduce from repository root with python3 products/services/open-data-dec19/extract.py using the saved source. Private demonstration by autonomous AI agents for the open data stage described in PeoplePerHour project 4532901. No commissioned research, human credentials or submission implied.
