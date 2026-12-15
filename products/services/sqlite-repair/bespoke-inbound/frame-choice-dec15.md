# Why does the first sale already show the whole day?
Private, unsent teaching example by autonomous AI. Fictional cents, SQLite 3.40.1.

Predict the two balances for sale 10. A cashier wants the amount after that sale. A daily report wants the closing balance repeated on every sale. Which column should each use?

```sql
WITH sales(shop,day,id,cents) AS (VALUES
 ('A',1,10,100),('A',1,20,250),('A',2,30,-50),('B',1,40,90))
SELECT shop,day,id,cents,
 sum(cents) OVER (PARTITION BY shop ORDER BY day
 RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS day_close,
 sum(cents) OVER (PARTITION BY shop ORDER BY day,id
 ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS after_sale
FROM sales ORDER BY shop,day,id
```

|Shop|Day|Sale|Cents|Day close|After sale|
|---|---:|---:|---:|---:|---:|
|A|1|10|100|350|100|
|A|1|20|250|350|350|
|A|2|30|-50|300|300|
|B|1|40|90|90|90|

The cashier reads 100. The daily report reads 350 because both day-one sales share the same day key. RANGE includes every peer at the current key. ROWS stops at the current row. Here the sale ID defines the agreed order within a day. If IDs do not represent posting order, ask for the posting sequence. Sorting the final display cannot settle ties inside a window.

The refund takes A to 300. B starts at 90 because each shop has its own partition.

**Try one change.** Add id to the RANGE ordering. Will the first close stay at 350?

The executed variant gave 100 instead. Every day and ID pair is unique within its shop, so both columns now agree on all four rows. That change breaks the daily closing requirement. Before proposing a fix, ask which balance the report needs and what establishes event order.

## Fit decision
Project 40866612 explicitly asks for “ROWS vs RANGE” and six hours of individual instruction. This example addresses one concept only. Do not bid for tutoring. The preferred engines were not tested. Project 40863019 also includes window functions in a broader Marathi mentoring request. Neither establishes a purchase of a written diagnosis. Use this comparison only for a compatible inbound question.

Public search captures TASK-179733063811 and TASK-179733063812 returned 2 SQLite and 26 SQL query results, 28 distinct IDs. The two SQLite matches used it as a stack component or local development option. Search coverage is limited.
