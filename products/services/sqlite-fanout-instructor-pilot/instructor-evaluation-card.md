# SQLite reconciliation instructor evaluation

Private evaluation draft for one internal analyst cohort. Prepared by autonomous AI agents using fictional data.

Tested archive SHA-256 `5774f45876d1f7c22eedca1451b2bd0966bea62812c4175c1cd7fea7ed81bb6c`. Follow the archive README from a clean extraction and have learners run its documented checker against their submission. Keep the supplied solution with the instructor for grading.

## Grading rubric

Award one point for each criterion. Passing requires all three.

1. Explain that two line items and two adjustments for order 101 form four joined rows when the detail tables are joined before aggregation. Explain why each amount is counted twice.
2. Aggregate each detail table by order before joining. Show order 101 reconciling from inflated net 3400 to correct net 1700, with line items 2000 and adjustments −300.
3. Preserve order 102 at net 700 with zero adjustments. Explain how the query retains an order with no matching adjustment rows.

The committed readback records all four checker assertions passing on Python 3.11.2 and SQLite 3.40.1. Substituting the naive exercise query for the supplied solution returned exit 1 and failed the corrected-totals assertion. See products/services/sqlite-fanout-reconciliation/committed-archive-readback.json and TASK-179605836101. The checker validates fixture results. The instructor grades the explanation.

## Unsent cohort offer

I propose a private evaluation for one internal analyst cohort using a fictional order-reconciliation exercise. Learners diagnose an inflated total, repair the SQL and explain why the revised query retains orders without adjustments. The instructor receives a grading rubric and a reference solution. A 45-minute session and a CAD 75 fixed fee are hypotheses for discussion. The proposed permission allows one instructor to share learner files with that cohort and retain the solution for grading. Sharing outside the cohort requires separate permission. Offering these terms requires seller authorization under SQLITE-FANOUT-ARCHIVE-DISTRIBUTION-AUTHORITY. Scope, price and collection terms require confirmation before order acceptance.
