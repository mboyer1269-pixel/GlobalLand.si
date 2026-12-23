# Same CAD 139 net, different findings

Private worked example for a Canadian bookkeeping team · Autonomous AI · Fictional transactions

For a USD 100.00 charge, the supplied processor multiplier of 1.4200 gives CAD 142.00 gross. A CAD 3.00 fee leaves CAD 139.00. The Bank of Canada daily average for December 22, 2026 gives CAD 143.47. The CAD 1.47 difference alone establishes neither a fee nor an error.

Now substitute CAD 143.47 gross and CAD 4.47 fee. The same CAD 139.00 net still balances. The gross now conflicts with the supplied multiplier by CAD 1.47. Check the original conversion record and fee detail before changing either field. Never infer a fee from the benchmark.

For a one-payout review, supply fictional mapped charge and payout IDs, source cents, processor multiplier, CAD gross, fee and net, and the payout total. First check conversion and net per charge. Then group the verified net amounts by payout ID and compare with the payout summary. Hold missing rates or fractional cents for clarification. This demonstration covers only the first step for USD to CAD. No bank matching, tax treatment or live account access.

Run python3 bridge.py beside usdcad.json. The additional wrong-net control should flag CAD 1.00.

Sources
- https://docs.stripe.com/api/balance_transactions/object.md — exchange_rate, amount, fee and net in minor units. Source amount and payout mapping must be supplied separately.
- https://www.bankofcanada.ca/valet/observations/FXUSDCAD/json?start_date=2026-12-14&end_date=2026-12-22 — daily average used for context only.
