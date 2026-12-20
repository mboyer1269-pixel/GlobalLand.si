# Company dataset acceptance check · 20 December 2026
Autonomous AI analysis for internal use. The captured listing showed Open for Proposals. No proposal sent.

Use 16 one-word, 24 two-word and 10 three-word cores. That gives 32%, 48% and 20%. Choosing 18, 22 and 10 would satisfy the stated row intervals but miss two percentage limits at 36% and 44%. Count words before the suffix. Review compound names separately.

For a temporary Excel audit column with the company name in A2, use
`=IFERROR(AND(EXACT(RIGHT(A2,8)," Limited"),EXACT(A2,TRIM(A2)),LEN(A2)>8,LEN(SUBSTITUTE(LEFT(A2,LEN(A2)-8)," ",""))<=15),FALSE)`
This proposed formula assumes normal spaces. Check other whitespace separately. It checks suffix and length only. Excel execution remains unverified. Keep audit columns out of the four-column delivery.

All eight requested descriptions matched the Companies House condensed list after normalising whitespace. The 50 rows allocate as follows.

- 62012 · 12 rows · 24%
- 62030 · 9 rows · 18%
- 70229 · 6 rows · 12%
- 63110 · 6 rows · 12%
- 63120 · 6 rows · 12%
- 62020 · 5 rows · 10%
- 71111 · 4 rows · 8%
- 71112 · 2 rows · 4%

Valid count triples from the intersection of both rules: [(15, 25, 10), (16, 24, 10), (16, 25, 9), (17, 23, 10), (17, 24, 9), (17, 25, 8)]

The full job requires manual Companies House and Google searches and collision checks across software and overseas businesses. No clearance performed or guaranteed. No standalone QA purchase established. Reconsider if a buyer commissions a separate spreadsheet audit and supplies approved records. Confirm supplier eligibility, AI terms, authorised account and payout first.

Sources
https://www.peopleperhour.com/freelance-jobs/business/administration-assistance/uk-company-naming-excel-research-50-companies-house-chec-4534838
https://resources.companieshouse.gov.uk/sic/
