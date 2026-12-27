WITH orders(id,day,state,cents) AS (
 VALUES (1,'2026-12-30','paid',1200),(2,'2026-12-30','paid',1200),
 (3,'2026-12-31','paid',350),(4,'2026-12-31','cancelled',900),
 (5,'2027-01-01','paid',500)
), lines(order_id,position) AS (VALUES (1,1),(1,2),(2,1),(3,1),(4,1),(5,1)),
paid AS (SELECT * FROM orders WHERE state='paid'),
daily AS (SELECT day,sum(cents) AS amount FROM paid GROUP BY day)
SELECT 'day' AS grain,day AS period,amount FROM daily
UNION ALL SELECT 'month',substr(day,1,7),sum(amount) FROM daily GROUP BY substr(day,1,7)
UNION ALL SELECT 'bad_join',substr(day,1,7),sum(cents) FROM paid JOIN lines ON id=order_id GROUP BY substr(day,1,7)
UNION ALL SELECT 'bad_distinct',substr(day,1,7),sum(DISTINCT cents) FROM paid GROUP BY substr(day,1,7)
ORDER BY 1,2;
