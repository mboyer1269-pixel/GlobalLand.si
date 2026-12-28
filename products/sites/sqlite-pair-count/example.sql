-- Fictional GBP postings in pence. Run in an empty SQLite database.
CREATE TABLE ledger(id TEXT PRIMARY KEY, supplier TEXT, label TEXT, ref TEXT, pence INTEGER, credit_for TEXT);
INSERT INTO ledger VALUES
 ('01','A','Elm Parts','0007',12500,NULL),
 ('02','B','Elm Parts Ltd','0007',12500,NULL),
 ('03','B','Elm Parts Ltd','CR1',-12500,'02'),
 ('04','C','Oak Supplies','0008',9200,NULL),
 ('05','D','Oak Supplies Ltd','0008',9200,NULL),
 ('06','D','Oak Supplies Ltd','8',9200,NULL),
 ('07','E','Oak Supplies Ltd','0008',9210,NULL);
CREATE VIEW pairs AS
 SELECT a.id first_id,b.id second_id,a.label first_name,b.label second_name,a.ref,a.pence,
 CASE WHEN EXISTS (SELECT 1 FROM ledger c WHERE c.pence<0 AND
 ((c.credit_for=a.id AND c.supplier=a.supplier) OR (c.credit_for=b.id AND c.supplier=b.supplier)))
 THEN 'inspect linked credit' ELSE 'check both payment records' END next_step
 FROM ledger a JOIN ledger b ON a.id<b.id AND a.supplier<>b.supplier AND a.ref=b.ref AND a.pence=b.pence
 WHERE a.pence>0 AND a.ref<>'';

INSERT INTO ledger VALUES ('08','F','Oak Branch','0008',9200,NULL),('09','G','West','0008',9200,NULL);
WITH edges AS (SELECT first_id,second_id FROM pairs WHERE ref='0008' AND pence=9200),
members AS (SELECT first_id id FROM edges UNION SELECT second_id FROM edges)
SELECT (SELECT count(*) FROM edges) AS comparisons,
 count(*) AS postings, count(DISTINCT supplier) AS suppliers
FROM members JOIN ledger USING(id);
