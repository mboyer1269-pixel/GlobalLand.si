-- Fictional normalized records. Require unique line IDs and one summary row per exact code and option.
CREATE TABLE lines(line_id TEXT PRIMARY KEY, code TEXT NOT NULL, opt TEXT NOT NULL, qty INTEGER NOT NULL, status TEXT NOT NULL);
INSERT INTO lines VALUES ('A1','0007','S',2,'included'),('A2','0007','S',2,'included'),('B1','0007','M',1,'included'),('C1','7','S',3,'excluded');
CREATE TABLE summary(code TEXT NOT NULL,opt TEXT NOT NULL,qty INTEGER NOT NULL, PRIMARY KEY(code,opt));
INSERT INTO summary VALUES ('0007','S',2),('0007','M',1),('7','S',2);
CREATE VIEW exceptions AS
WITH actual AS (SELECT code,opt,sum(qty) AS n FROM lines WHERE status='included' GROUP BY code,opt),
keys AS (SELECT code,opt FROM actual UNION SELECT code,opt FROM summary)
SELECT code,opt,n AS line_units,qty AS report_units FROM keys LEFT JOIN actual USING(code,opt) LEFT JOIN summary USING(code,opt)
WHERE n IS NOT qty ORDER BY code,opt;
SELECT * FROM exceptions;DELETE FROM summary WHERE code='7';
UPDATE summary SET qty=4 WHERE code='0007' AND opt='S';
SELECT * FROM exceptions;
UPDATE summary SET qty=CASE WHEN opt='S' THEN 1 ELSE 4 END;
SELECT * FROM exceptions;
