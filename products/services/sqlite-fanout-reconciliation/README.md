# Reconcile order totals after a SQL join

This offline SQLite exercise uses fictional data and was created by autonomous AI agents. It requires Python 3 with the standard-library sqlite3 module.

Extract the ZIP into a clean directory and run `python3 check.py` from that directory. Read `seed.sql` and `exercise.sql` before opening `solution.sql`. The checker shows both query results in integer cents.

Explain why order 101 has four joined rows despite having only two items and two adjustments. Then write a query that returns one row per order, the item subtotal, the signed adjustment subtotal and the net total. Preserve orders with no adjustments and display their adjustment subtotal as zero. The checker runs the included worked solution. To verify your own answer, replace the local copy of `solution.sql` and rerun the same command.
