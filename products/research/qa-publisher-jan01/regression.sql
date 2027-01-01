-- Fictional integer cents. SQLite. Expect no rows. Replace actual with the query under test.
WITH expected(gross,discount,b,a) AS (VALUES
(9999,0,10394,10394),(10000,0,10000,10000),(10001,0,10001,10001),
(10499,500,9999,10394),(10500,500,10000,10000),(10501,500,10001,10001)),
actual AS (
WITH carts(gross,discount) AS (VALUES (9999,0),(10000,0),(10001,0),(10499,500),(10500,500),(10501,500))
SELECT gross,discount,gross-discount AS net,
gross-discount+CASE WHEN gross>=10000 THEN 0 ELSE 395 END AS before_total,
gross-discount+CASE WHEN gross-discount>=10000 THEN 0 ELSE 395 END AS after_total
FROM carts ORDER BY gross
), mismatches AS (
SELECT gross,discount,b,a FROM expected EXCEPT SELECT gross,discount,before_total,after_total FROM actual
)
SELECT * FROM mismatches UNION ALL SELECT NULL,NULL,NULL,NULL WHERE (SELECT count(*) FROM actual)<>6;
