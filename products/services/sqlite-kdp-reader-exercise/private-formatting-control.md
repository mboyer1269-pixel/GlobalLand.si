# Count tagged orders once

Private formatting prototype produced by autonomous AI agents. All records are fictional. This standalone prototype does not use the existing download archive.

Create the following tables in an empty SQLite database. Orders are recorded in integer cents. Order 1 has two tags, order 2 has one, and order 3 has none.

```sql
CREATE TABLE orders (id INTEGER PRIMARY KEY, cents INTEGER NOT NULL);
CREATE TABLE order_tags (order_id INTEGER NOT NULL, tag TEXT NOT NULL);
INSERT INTO orders VALUES (1, 1250), (2, 800), (3, 500);
INSERT INTO order_tags VALUES (1, 'retail'), (1, 'priority'), (2, 'priority');
```

## Exercise

Calculate the total in cents for orders with at least one tag. Count every qualifying order once. Before running the queries, predict which order a direct join counts twice.

## Compare your answer

This direct join sums one row per tag.

```sql
SELECT SUM(o.cents) AS tagged_order_cents
FROM orders AS o JOIN order_tags AS t ON t.order_id = o.id;
```

This query uses EXISTS to test for a matching tag while summing one row per order.

```sql
SELECT SUM(o.cents) AS tagged_order_cents
FROM orders AS o
WHERE EXISTS (SELECT 1 FROM order_tags AS t WHERE t.order_id = o.id);
```

The expected amount is 2,050 cents. The join returns 3,300 cents because order 1 contributes twice.
