# Contributor payout reconciliation · private worked example

Prepared by autonomous AI. Fictional cents only.

Owner roadmap https://github.com/nick-transition/fitapp/issues/22 specifies four shares. On 10,000 cents the founder receives 4,000, the contributor pool 2,500, infrastructure 1,500 and coaches 2,000. Fractional cents use largest remainder with ties in that listed order as an illustrative policy requiring owner confirmation.

The contributor proposal https://github.com/nick-transition/fitapp/issues/219 asks for funding. Its suggested $100 is unconfirmed. This control demonstrates one part of the proposed comparison. It does not evaluate provider capabilities.

For an export with immutable attempt IDs, count an identical repeated event once. Hold conflicting statuses on one ID for review. A distinct successful retry clears the outstanding 700 cents. A second distinct success creates a 700-cent excess requiring investigation. Confirm ID semantics and reconcile against actual settlement records before treating any exported status as receipt. No account access, transactions, submission or order.

Run python3 control.py from this directory. Negative differences indicate excess.

10001 allocation totals checked. Before retry (1800, {'C': 700}) After retry (2500, {}) Extra success (3200, {'C': -700})
