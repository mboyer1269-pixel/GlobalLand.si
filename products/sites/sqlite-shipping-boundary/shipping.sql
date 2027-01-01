SELECT 'ready' AS status;
WITH basket(pence) AS (VALUES (9999),(10000),(10001))
SELECT pence,
       pence + CASE WHEN pence >= 10000 THEN 0 ELSE 395 END AS inclusive,
       pence + CASE WHEN pence > 10000 THEN 0 ELSE 395 END AS strict
FROM basket ORDER BY pence;
