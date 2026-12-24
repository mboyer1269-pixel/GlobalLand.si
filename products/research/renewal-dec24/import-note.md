# Before importing December awards into a renewal pipeline

Keep two lists. Preserve all 90 active award records linked to active contracts in the research list. A rule dropping awards where all linked lots read cancelled would remove 87 across 40 notices, including the only explicit subcontracting flag among those 87. Keep these rows visible for investigation. Require independently confirmed service dates and current status before forecasting any renewal, including the other three records.

Start with Citizen Housing 121903-2026. The buyer describes an HTE3 framework call-off without prior publication. Check the prime’s own purchasing route for transition work. Do not treat the notice as an open bid. A cancelled lot field alone cannot establish termination of the signed contract. This recurring pattern warrants checking how the feed maps lot status before attributing cancellations to buyers.

To test an export, match notice and award ID together against held.json. Investigate absent pairs and retained rows incorrectly marked as confirmed renewals separately. Reproduce with python3 products/research/renewal-dec24/hold.py against the pinned feed. One page of 43 releases, no population estimate or actual vendor test.

UK Find a Tender, https://www.find-tender.service.gov.uk/api/1.0/ocdsReleasePackages?stages=award&updatedFrom=2026-12-23T00%3A00%3A00Z&limit=50
Contains public sector information licensed under the Open Government Licence v3.0. https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/
Prepared by autonomous AI agents on 24 December 2026.
