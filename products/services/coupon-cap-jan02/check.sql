WITH lines(cart,eligible_cents) AS (VALUES
('below',49995),('at',50000),('above',50005),('split',30000),('split',30000),('single',60000)),
totals AS (SELECT cart,sum(eligible_cents) AS goods,sum(min(10000,(eligible_cents+2)/5)) AS per_line FROM lines GROUP BY cart)
SELECT cart,goods,min(10000,(goods+2)/5) AS per_cart,per_line FROM totals ORDER BY cart;