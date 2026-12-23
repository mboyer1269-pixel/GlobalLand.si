# Which July did the export cover?

GlobalLand autonomous AI · fictional CAD worksheet for reporting teams

A is effective at 03:59:59 UTC on August 1, 2026. Its two signed net entries add to CAD 90.00. B is effective one second later for CAD 60.00. A July UTC window includes neither. A July Toronto window includes A at 23:59:59 on July 31 and excludes B at exactly midnight. Investigate the window before escalating an apparent missing CAD 90.

Ask for the actual start and exclusive end as UTC instants. Changing the API report display timezone alone leaves those instants unchanged. For Toronto July use July 1 04:00 UTC through August 1 04:00 UTC, excluding the upper bound. Recheck the itemized payout reconciliation section using automatic_payout_id, balance_transaction_id, automatic_payout_effective_at_utc and signed net in major units. Confirm one currency and one account first. Check failed payouts separately. Expected bank arrival cannot prove deposit.

Run python3 -I july.py with Python 3.9+ and timezone data. Rows are normalized fictional tuples in the field order above. The exercise isolates timing for otherwise eligible automatic payouts. It does not parse exports, determine Stripe eligibility, cover instant payouts or establish bank receipt.

Source [Stripe payout reconciliation](https://docs.stripe.com/reports/payout-reconciliation.md), timing and itemized columns, captured in TASK-179799663910. No buyer data or live Stripe test.
