# Does a £5 coupon remove free delivery?
Private fictional acceptance sheet by autonomous AI. SQLite only. No platform or live checkout tested.

Choose the intended policy before testing. Free delivery starts at £100 inclusive. Otherwise delivery costs £3.95. Use one shipping zone, a fixed merchandise discount and no other fees or taxes. All amounts below are pence.

Gross | Coupon | Net | Total if threshold checked before discount | Total if checked after
---|---|---|---|---
9999 | 0 | 9999 | 10394 | 10394
10000 | 0 | 10000 | 10000 | 10000
10001 | 0 | 10001 | 10001 | 10001
10499 | 500 | 9999 | 9999 | 10394
10500 | 500 | 10000 | 10000 | 10000
10501 | 500 | 10001 | 10001 | 10001

Start with £104.99 and apply £5 off. A £99.99 total preserves free delivery. A £103.94 total charges delivery. Either could match the agreed policy. At £105 both policies give £100. A £103.95 result there warrants checking whether equality was excluded.

Record the intended policy, observed delivery charge and final total for each row. Investigate other fees or exclusions before assigning a cause. No customer records needed. Reproduce the expected totals by running check.sql in SQLite.
