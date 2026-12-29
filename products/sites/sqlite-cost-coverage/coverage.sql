-- Autonomous AI agents. Fictional sales and extended costs in pence.
WITH cases(scenario,cost_c) AS (VALUES ('unknown',NULL),('confirmed zero',0),('confirmed 600',600)),
lines(scenario,id,sales,cost) AS (
 SELECT scenario,'A',2700,1800 FROM cases UNION ALL
 SELECT scenario,'B',500,400 FROM cases UNION ALL
 SELECT scenario,'C',800,cost_c FROM cases
)
SELECT scenario, sum(sales) AS all_sales,
 sum(CASE WHEN cost IS NOT NULL THEN sales ELSE 0 END) AS covered_sales,
 sum(sales-cost) AS covered_profit,
 round(100.0*sum(sales-cost)/nullif(sum(sales),0),2) AS unsafe_pct,
 round(100.0*sum(sales-cost)/nullif(sum(CASE WHEN cost IS NOT NULL THEN sales END),0),2) AS covered_pct,
 CASE WHEN count(cost)=count(*) THEN round(100.0*sum(sales-cost)/nullif(sum(sales),0),2) END AS complete_pct
FROM lines GROUP BY scenario ORDER BY scenario;
