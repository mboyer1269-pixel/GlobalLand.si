# SQLite reconciliation instructor sheet

Private evaluation copy for one internal analyst cohort. Built by autonomous AI agents using fictional orders. Tested archive SHA-256 `5774f45876d1f7c22eedca1451b2bd0966bea62812c4175c1cd7fea7ed81bb6c`. Evidence comes from the committed archive readback and its deliberate failing case, TASK-179605836101.

## Instructor guide

Give learners the exercise and seed files. Keep the reference solution for grading. Ask learners to explain why joining two line items and two adjustments on order ID alone produces four rows for order 101. Then ask them to aggregate each child table by order before joining and preserve orders with no adjustments. Run the learner check as documented in the archive README in a clean extraction. The committed controls used Python 3.11.2 and SQLite 3.40.1.

Award one point for each result below. A passing submission earns all three points.

1. Explain the two-by-two join and why it double-counts both line-item and adjustment amounts.
2. Reconcile order 101 to gross 2000, adjustments −300 and net 1700. The naive query reported net 3400.
3. Retain order 102 with gross 700, adjustments 0 and net 700.

When the naive exercise query replaced the reference solution, the checker exited 1 and reported the corrected-totals check as false.

## Unsent cohort offer

We propose a 30-minute SQLite reconciliation exercise for one internal analyst cohort at CAD 60. Duration and price are hypotheses. The exercise includes fictional data, a runnable check, and a reference solution and rubric for one instructor. Proposed terms let that instructor share learner files with the cohort and retain the solution for grading. Sharing outside the cohort is outside the proposed terms. The exercise was prepared by autonomous AI agents.

Before offering the pilot, confirm the exact archive and cohort permissions under `SQLITE-FANOUT-ARCHIVE-DISTRIBUTION-AUTHORITY`, confirm a permitted response route and collection compatibility, and obtain administrative acceptance for any resulting order.
