WITH carts(gross,discount) AS (VALUES (9999,0),(10000,0),(10001,0),(10499,500),(10500,500),(10501,500))
SELECT gross,discount,gross-discount AS net,
gross-discount+CASE WHEN gross>=10000 THEN 0 ELSE 395 END AS before_total,
gross-discount+CASE WHEN gross-discount>=10000 THEN 0 ELSE 395 END AS after_total
FROM carts ORDER BY gross;