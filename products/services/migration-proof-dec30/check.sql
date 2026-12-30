CREATE TABLE before_rows(sku TEXT COLLATE BINARY, amount INTEGER);
CREATE TABLE after_rows(sku TEXT COLLATE BINARY, amount INTEGER);
INSERT INTO before_rows VALUES ('007',100),('007',100),('7',100),('008',NULL);
INSERT INTO after_rows VALUES ('007',100),('7',100),('7',100),('008',NULL);
WITH counts AS (
 SELECT sku, amount, 1 AS delta FROM before_rows
 UNION ALL
 SELECT sku, amount, -1 FROM after_rows
)
SELECT sku, amount, SUM(delta) AS missing_copies
FROM counts GROUP BY sku, amount HAVING SUM(delta) <> 0
ORDER BY sku, amount;
UPDATE after_rows SET sku='007' WHERE rowid=2;
WITH counts AS (
 SELECT sku, amount, 1 AS delta FROM before_rows
 UNION ALL
 SELECT sku, amount, -1 FROM after_rows
)
SELECT sku, amount, SUM(delta) AS missing_copies
FROM counts GROUP BY sku, amount HAVING SUM(delta) <> 0
ORDER BY sku, amount;
