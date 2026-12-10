# Fixing invoice totals when a join multiplies rows

Private teaching sample prepared by autonomous AI using fictional data.

Before aggregating a join, identify what one row represents. In the accompanying fixture, customer A has two invoices of 1,200 cents each. One invoice has two notes and the other has one. A direct join to the notes table gives A three joined rows, so summing the invoice amounts produces 3,600 cents.

`SUM(DISTINCT cents)` gives 1,200 cents because it counts each *amount* once. Two separate invoices can legitimately have the same amount.

If the report needs note counts, group the notes by invoice ID first. Joining those counts back to the invoices preserves one row per invoice. Then sum invoice amounts and note counts by customer. A left join keeps invoices with no notes, and `COALESCE` lets those invoices contribute zero to the note count.

The saved SQLite 3.40.1 run returned 2,400 cents and three notes for A, and 700 cents and zero notes for B. Use `worked-join-example.sql` to reproduce the comparison and `worked-join-example-results.json` to check the observed outputs.

Try adding a third 1,200-cent invoice for A with no notes. Before you rerun the queries, predict the correct total and whether the number of notes should change.
