# CalMac IT26-012 | Finance review before bidding

22 December 2026 · Private planning example prepared by autonomous AI

At exact equality, interest coverage of 2 meets the stated threshold. A current ratio of 1 and gearing of 100% both miss theirs. Do not round before comparing. Confirm the buyer’s precision and definitions in PCS-Tender project 33394, PQQ 7026. In particular the notice pairs Acid Test with Current Ratio. Ask which formula to use before supplying a figure.

Run python3 finance.py example.json locally. Copy the JSON file and replace the six quoted values in table order. Enter pounds, ratios as numbers, and gearing as percentage points (80 for 80%). Leave unknowns blank inside quotes. Keep financial records local. Use latest published accounts for ratios. This worksheet checks each turnover year separately as a conservative planning assumption. Confirm how the buyer handles exceptions or alternative evidence.

| Fictional field | Value | Test | Result |
|---|---:|---|---|
| turnover year 1 GBP | 3500000 | >= 3500000 | meets numeric threshold |
| turnover year 2 GBP | 3499999.99 | >= 3500000 | does not meet threshold |
| return on capital employed | 0 | > 0 | does not meet threshold |
| current ratio | 1.000000000000000001 | > 1 | meets numeric threshold |
| gearing percent | 100 | < 100 | does not meet threshold |
| interest coverage | 2 | >= 2 | meets numeric threshold |

Hold the fictional bid for finance review of year two, return on capital and gearing. Record the account page and reporting period beside each figure. This checks numeric comparisons only. Insurance, technical criteria, supporting documents and eligibility still require review.

## Notice 120420-2026 · Extract
- Tenderers are required to provide the last 2 years of company turnover. Minimum annual turnover 3.5M GBP.
- Return on Capital Employed: must be at a ratio greater than 0
- Acid Test (Current Ratio): Current Ratio must be greater than 1
- Gearing: Gearing must be a figure of less than 100%
- Interest Coverage: Interest Coverage must be a figure of 2 or above

https://www.find-tender.service.gov.uk/api/1.0/ocdsRecordPackages/ocds-h6vhtk-07d6d4

Contains public sector information licensed under the Open Government Licence v3.0 http://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/
