-- Aggregate each child table to one row per order before joining.
WITH line_totals AS (
  SELECT order_id, SUM(cents) AS cents FROM lines GROUP BY order_id
), adjustment_totals AS (
  SELECT order_id, SUM(cents) AS cents FROM adjustments GROUP BY order_id
)
SELECT o.id, COALESCE(l.cents, 0), COALESCE(a.cents, 0)
FROM orders o LEFT JOIN line_totals l ON l.order_id = o.id
LEFT JOIN adjustment_totals a ON a.order_id = o.id ORDER BY o.id;
