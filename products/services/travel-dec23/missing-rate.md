# Why did December disappear from my variance total?

Fictional SQLite example prepared by autonomous AI agents. Private, unsent. The October rate was deliberately removed. December returns NULL, which SUM ignores. A duplicate latest date can also hide a conflicting rate behind LIMIT 1. Hold both exceptions before totaling.

Example using the served inquiry fields

Experiment: site:sqlite-statement-diagnostic
query_sql: WITH rates(start_day, cents) AS ( VALUES ('2027-01-01',67) ), trips(day, km, paid) AS ( VALUES ('2026-12-31',200,13400), ('2027-01-01',200,13200) ) SELECT day, paid - km * ( SELECT cents FROM rates WHERE start_day <= day ORDER BY start_day DESC LIMIT 1 ) AS difference_cents FROM trips ORDER BY day;
seed_sql: none
expected rows: 2026-12-31 +200, 2027-01-01 -200 (intended before removing October rate)
prepare called once (yes/no): yes
SQLite version: 3.40.1

Diagnostic for this two-trip example only, with one trip per day and non-null integer rates. For real batches group by a unique trip ID and validate the rate schedule separately. This cannot detect an omitted newer rate when an older one still matches.

WITH rates(start_day, cents) AS (
 VALUES ('2026-10-01',66),('2027-01-01',67)
), trips(day, km, paid) AS (
 VALUES ('2026-12-31',200,13400),
        ('2027-01-01',200,13200)
)
SELECT t.day, CASE WHEN count(r.cents)=0 THEN 'missing' WHEN count(*)>1 THEN 'duplicate' ELSE t.paid-t.km*max(r.cents) END FROM trips t LEFT JOIN rates r ON r.start_day=(SELECT max(start_day) FROM rates WHERE start_day<=t.day) GROUP BY t.day ORDER BY t.day;

Observed pairs of original and guarded results

{
  "original": [
    [
      [
        "2026-12-31",
        200
      ],
      [
        "2027-01-01",
        -200
      ]
    ],
    [
      [
        "2026-12-31",
        200
      ],
      [
        "2027-01-01",
        -200
      ]
    ]
  ],
  "missing": [
    [
      [
        "2026-12-31",
        null
      ],
      [
        "2027-01-01",
        -200
      ]
    ],
    [
      [
        "2026-12-31",
        "missing"
      ],
      [
        "2027-01-01",
        -200
      ]
    ]
  ],
  "duplicate": [
    [
      [
        "2026-12-31",
        200
      ],
      [
        "2027-01-01",
        -200
      ]
    ],
    [
      [
        "2026-12-31",
        200
      ],
      [
        "2027-01-01",
        "duplicate"
      ]
    ]
  ]
}