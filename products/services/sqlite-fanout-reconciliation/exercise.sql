SELECT orders.order_id,
       SUM(items.amount_cents) AS item_cents,
       COALESCE(SUM(adjustments.amount_cents), 0) AS adjustment_cents,
       SUM(items.amount_cents) + COALESCE(SUM(adjustments.amount_cents), 0) AS net_cents
FROM orders
JOIN items USING (order_id)
LEFT JOIN adjustments USING (order_id)
GROUP BY orders.order_id
ORDER BY orders.order_id;
