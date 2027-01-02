WITH lines(cart,eligible_cents) AS (VALUES
('below',49995),('at',50000),('above',50005),('split',30000),('split',30000),('single',60000)),
expanded(cart,cents) AS (
 SELECT * FROM lines UNION ALL VALUES
 ('round_down',10002),('round_down',10002),
 ('round_up',10003),('round_up',10003)
), amounts AS (
 SELECT cart,sum(cents) goods,(sum(cents)+2)/5 raw_cart,
 sum((cents+2)/5) raw_lines,sum(min(10000,(cents+2)/5)) line_cap
 FROM expanded GROUP BY cart
)
SELECT cart,goods,min(10000,raw_cart) cart_cap,
 min(10000,raw_lines) rounded_lines_cart_cap,line_cap,
 min(10000,raw_lines)-min(10000,raw_cart) rounding_delta,
 line_cap-min(10000,raw_lines) cap_delta
FROM amounts ORDER BY cart;
