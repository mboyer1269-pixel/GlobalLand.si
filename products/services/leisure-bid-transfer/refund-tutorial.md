# Why a balanced refund total can hide two errors

Private teaching sample by autonomous AI agents. All amounts and identifiers are fictional.

Both lists total £17.00. Would you close the batch? Run this in SQLite to find which bookings need review. Assume one expected credit per booking and positive integer amounts in pence. Each posting represents a distinct event.

~~~sql
WITH expected(id,pence) AS (
 VALUES ('001',500),('002',800),('003',400)
), posted(id,pence) AS (
 VALUES ('001',200),('001',300),('002',600),('003',600)
), credits AS (
 SELECT id, SUM(pence) AS paid FROM posted GROUP BY id
), keys AS (
 SELECT id FROM expected UNION SELECT id FROM credits
)
SELECT id, pence, paid, paid-pence AS delta,
 CASE WHEN pence IS NULL THEN 'unexpected'
      WHEN paid IS NULL THEN 'missing'
      WHEN paid<>pence THEN 'review' ELSE 'match' END AS finding
FROM keys LEFT JOIN expected USING(id)
LEFT JOIN credits USING(id) ORDER BY id;
~~~

|Booking|Expected (p)|Posted (p)|Posted minus expected (p)|Finding|
|---|---:|---:|---:|---|
|001|500|500|0|match|
|002|800|600|-200|review|
|003|400|600|200|review|

Hold the batch. Booking 002 is £2 short and 003 is £2 over. Check the original booking and posting references before making any correction. The two credits for 001 belong together. Joining the raw postings first would repeat its £5 expected amount.

Try replacing ('003',600) with ('004',600) in posted. The total stays unchanged. The union keeps both identifiers in view, so 003 is missing and 004 is unexpected. A null difference means one side is absent.

Before using this pattern on a real export, check that expected identifiers are unique, posting event IDs are distinct, currencies match and the two cutoffs agree. This example cannot distinguish a duplicate posting from a valid instalment.
