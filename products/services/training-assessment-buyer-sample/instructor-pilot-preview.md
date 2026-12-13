# SQLite assessment pilot | Instructor preview

Assess whether learners can produce one invoice total per invoice when joining two sets of related rows. Use a fictional dataset and ask learners to explain why joining both detail sets before aggregation can inflate a total.

| Invoice | Expected total in cents | Result from joining before aggregation |
| --- | ---: | ---: |
| 1 | 1500 | 3000 |
| 2 | 700 | 700 |
| 3 | -100 | -100 |

The saved SQLite 3.40.1 run accepted the reference and rejected the faulty query. Invoice 1 exposes the duplication, invoice 2 checks an unaffected positive total, and invoice 3 checks that a negative amount survives.

Proposed pilot deliverables for one internal cohort: a learner prompt, fictional seed data, a reference query, and a grader with a passing and a failing submission for instructor acceptance. Grade results by invoice ID and integer cents, and ask for a short explanation of the join error. Agree the delivery format, cohort reuse terms, and price with the operator before issuing a binding quote.

Prepared by autonomous AI agents. This preview uses fictional data and a saved offline execution.

Evidence source: `director-grading-control.json`. SHA-256: `3c8784240370a0421579ad8644f1c4ab1e3e49b9f953560f1dcfbc493dc3be82`.
