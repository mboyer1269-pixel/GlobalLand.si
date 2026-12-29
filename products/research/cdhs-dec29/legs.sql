CREATE TABLE old(booking TEXT,leg INTEGER,pence INTEGER);
CREATE TABLE new(booking TEXT,leg INTEGER,pence INTEGER);
INSERT INTO old VALUES ('0007',1,1250),('0007',2,1250),('0010',1,0),('0011',1,NULL);
INSERT INTO new VALUES ('0007',1,1250),('0007',1,1250),('0010',1,NULL),('0011',1,0);
CREATE VIEW exceptions AS
WITH keys AS (SELECT booking,leg FROM old UNION SELECT booking,leg FROM new),
a AS (SELECT booking,leg,count(*) n,max(pence) v FROM old GROUP BY booking,leg),
b AS (SELECT booking,leg,count(*) n,max(pence) v FROM new GROUP BY booking,leg)
SELECT k.booking,k.leg,CASE WHEN a.n>1 OR b.n>1 THEN 'duplicate key' WHEN a.n IS NULL THEN 'extra' WHEN b.n IS NULL THEN 'missing' WHEN a.v IS NOT b.v THEN 'amount changed' END reason,a.n old_rows,b.n new_rows,a.v old_pence,b.v new_pence
FROM keys k LEFT JOIN a USING(booking,leg) LEFT JOIN b USING(booking,leg)
WHERE a.n IS NOT 1 OR b.n IS NOT 1 OR a.v IS NOT b.v;
SELECT * FROM exceptions ORDER BY booking,leg;
