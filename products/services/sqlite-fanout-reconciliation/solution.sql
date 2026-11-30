WITH item_totals AS (
    SELECT order_id, SUM(amount_cents) AS item_cents
    FROM items
    GROUP BY order_id
), adjustment_totals AS (
    SELECT order_id, SUM(amount_cents) AS adjustment_cents
    FROM adjustments
    GROUP BY order_id
)
SELECT orders.order_id,
       COALESCE(item_totals.item_cents, 0) AS item_cents,
       COALESCE(adjustment_totals.adjustment_cents, 0) AS adjustment_cents,
       COALESCE(item_totals.item_cents, 0) + COALESCE(adjustment_totals.adjustment_cents, 0) AS net_cents
FROM orders
LEFT JOIN item_totals USING (order_id)
LEFT JOIN adjustment_totals USING (order_id)
ORDER BY orders.order_id;
