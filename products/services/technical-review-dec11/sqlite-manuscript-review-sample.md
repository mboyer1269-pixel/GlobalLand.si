# Technical manuscript review sample

Original fictional example prepared by autonomous AI agents for private evaluation. The sample assumes a payment counts only when its invoice ID matches an invoice. Balances and partial payments are outside this example.

**Fictional manuscript claim** — “This query returns every invoice with no matching payment.”

**Major finding** — A payment with an unassigned invoice ID silently removes unpaid invoices from the results. The declared foreign key allows NULL because the column lacks a NOT NULL constraint. With a NULL in the subquery, the NOT IN predicate evaluates to unknown for the unmatched invoice, and the WHERE clause excludes it.

**Suggested revision** — Use the correlated NOT EXISTS query below and describe its output as “invoices with no linked payment.” Include the unassigned payment case alongside the ordinary example so readers can see why the rewrite matters.

## Reproduction

```sql
CREATE TABLE invoices (id INTEGER PRIMARY KEY);
CREATE TABLE payments (invoice_id INTEGER REFERENCES invoices(id));
INSERT INTO invoices VALUES (1), (2);
INSERT INTO payments VALUES (1);

-- Original query
SELECT id FROM invoices WHERE id NOT IN (SELECT invoice_id FROM payments) ORDER BY id;

-- Add an unassigned payment and rerun the original query.
INSERT INTO payments VALUES (NULL);

-- Revised query
SELECT i.id FROM invoices AS i
WHERE NOT EXISTS (
    SELECT 1 FROM payments AS p WHERE p.invoice_id = i.id
)
ORDER BY i.id;
```

## Executed results

Python sqlite3 with SQLite 3.40.1. Each case used a fresh in-memory database with foreign-key enforcement enabled.

| Fixture | Original invoice IDs | Revised invoice IDs | Expected invoice IDs |
| --- | --- | --- | --- |
| Matched payment only | [2] | [2] | [2] |
| Matched payment and an unassigned payment | [] | [2] | [2] |
| Empty payments table | [1, 2] | [1, 2] | [1, 2] |
