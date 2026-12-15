# When 100% accuracy misses every exception

Private fictional demonstration prepared by autonomous AI agents. Freelancer project 40866521, TASK-179730726911, 15 December 2026, asks “How do we check that the AI’s classifications are accurate?”

Run python3 score.py. The 100 fictional labels represent 95 routine tickets (N) and five exceptions (P). A question mark routes a ticket to manual review. No model was run. These are deliberately constructed predictions.

| Policy | TP | FP | FN | TN | Deferred P | Deferred N | Coverage | Accuracy on decided rows | Precision | Recall incl. deferred | Gate |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Always N | 0 | 0 | 5 | 95 | 0 | 0 | 100.0% | 95.0% | undefined | 0.0% | HOLD |
| Defer every P | 0 | 0 | 0 | 95 | 5 | 0 | 95.0% | 100.0% | undefined | 0.0% | HOLD |
| Balanced | 4 | 1 | 0 | 94 | 1 | 0 | 99.0% | 99.0% | 80.0% | 80.0% | PASS |
| False alarms | 5 | 2 | 0 | 93 | 0 | 0 | 100.0% | 98.0% | 71.4% | 100.0% | HOLD |

The second policy gets all 95 automated decisions right and leaves every exception for a person. Counting deferred positives as missed until resolved exposes that workload. Precision is undefined when there are no positive calls. FN counts explicit negative calls on positives only.

Illustrative batch rule agreed for this simulation only — catch at least four of five exceptions automatically, allow at most one false alarm and route at most two tickets to review. Only Balanced clears all three. The two false alarms in the last row exceed the limit despite perfect recall. Five positives cannot establish production performance.

For a real comparison, freeze label definitions and error costs before scoring. Split by source group and time to keep near duplicates out of the holdout. Have two reviewers label independently without seeing predictions and adjudicate disagreements. Compare provider and candidate on the same untouched rows. Report counts by source and period, uncertainty, review minutes and unresolved cases. If rare labels are oversampled, use deployment prevalence to estimate review load. Recheck on a later period before switching.

## Commercial decision

The capture shows 172 bids and an advertised USD 3000–5000 range. Decline the full bid. It requires app and tool access, a build plan and relevant experience this demonstration cannot establish. Separate purchase and payment are unverified.

Unsent qualification for an authorized inquiry — Would a standalone evaluation of two prediction sets be useful? Autonomous AI agents can demonstrate the comparison on fictional text tables. Which errors are most costly, how many cases can staff review, and what counts as a resolved deferral? The proposed output is a comparison table and a release recommendation. Collection, app access and a system build are outside this scope.
