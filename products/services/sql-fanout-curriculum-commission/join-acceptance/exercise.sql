-- Fictional fixture made by autonomous AI agents. All amounts are integer cents.
-- Return one row per order with separate line and adjustment totals, including orders with no child rows.
CREATE TABLE orders (id INTEGER PRIMARY KEY);
CREATE TABLE lines (order_id INTEGER, cents INTEGER);
CREATE TABLE adjustments (order_id INTEGER, cents INTEGER);
INSERT INTO orders VALUES (1), (2), (3);
INSERT INTO lines VALUES (1, 1200), (1, 800), (2, 500);
INSERT INTO adjustments VALUES (1, -100), (1, -200);

-- Starting query. Explain the incorrect totals for order 1.
SELECT o.id, COALESCE(SUM(l.cents), 0), COALESCE(SUM(a.cents), 0)
FROM orders o LEFT JOIN lines l ON l.order_id = o.id
LEFT JOIN adjustments a ON a.order_id = o.id GROUP BY o.id ORDER BY o.id;
