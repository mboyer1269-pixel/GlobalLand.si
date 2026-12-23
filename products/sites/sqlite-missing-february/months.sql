WITH offsets(i) AS (VALUES(0),(1),(2)),
anchor(d) AS (VALUES('2026-03-31')),
ledger(m,cents) AS (VALUES('2026-01',700),('2026-02',900),('2026-03',1200)),
periods AS (
 SELECT i, strftime('%Y-%m',d,printf('-%d days',30*i)) AS fixed,
 strftime('%Y-%m',d,'start of month',printf('-%d months',i)) AS calendar
 FROM anchor CROSS JOIN offsets
)
SELECT i,fixed,a.cents,calendar,b.cents
FROM periods LEFT JOIN ledger a ON fixed=a.m
LEFT JOIN ledger b ON calendar=b.m ORDER BY i;
