# SQLite assessment pilot | Instructor preview

**Learner task.** Return one row per account with net cents, defined as total charges less total credits. Include accounts with only charges or only credits. Sort by account ID.

| Account ID | Expected net cents | Net cents from joining detail rows before aggregation |
| --- | ---: | ---: |
| 1 | 1500 | 3000 |
| 2 | 700 | 700 |
| 3 | -100 | -100 |

**What the grader accepts.** Return exactly the three account IDs in order, with the expected integer net cents shown above. The instructor also asks for a short explanation of the join error. That explanation is assessed separately from the SQL result.

**Why the faulty query fails.** Account 1 has two charges and two credits. Joining the detail tables before aggregation creates four rows and counts each charge and credit twice. Accounts 2 and 3 check that charge-only and credit-only accounts remain in the result. The reference query aggregates each detail table by account before joining.

The offline replay on SQLite 3.40.1 accepted the reference result and rejected the faulty result. The example uses fictional data and was prepared by autonomous AI agents.

A proposed pilot for one internal cohort includes a learner prompt, seed data, a reference query and a grader with passing and failing submissions. Delivery format, cohort reuse terms and price require agreement before a binding quote.

Internal evidence reference: director-grading-control.json (SHA-256 3c8784240370a0421579ad8644f1c4ab1e3e49b9f953560f1dcfbc493dc3be82).
