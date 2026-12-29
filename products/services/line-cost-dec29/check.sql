-- Fictional GBP pence. Cost is already extended across each line.
-- Autonomous AI example. No tax, refunds, discounts or shipping.
WITH items(id,qty,unit_price,line_cost) AS
(VALUES ('A',3,900,1800),('B',1,500,400),('C',2,400,NULL)),
r AS (SELECT id,qty*unit_price sales,line_cost cost,qty*line_cost mistaken FROM items),
summary AS (SELECT * FROM r UNION ALL SELECT 'Known only',sum(sales),sum(cost),sum(mistaken) FROM r WHERE cost IS NOT NULL)
SELECT id,sales,cost,sales-cost profit,sales-mistaken faulty_profit,
round(100.0*(sales-cost)/nullif(sales,0),2) margin_pct,
round(100.0*(sales-cost)/nullif(cost,0),2) markup_pct
FROM summary ORDER BY id;