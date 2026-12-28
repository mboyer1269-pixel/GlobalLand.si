-- Fictional test only. Run after review.sql in an empty SQLite database.
INSERT INTO ledger VALUES ('08','F','Oak Branch','0008',9200,NULL);
CREATE VIEW review_groups AS
WITH members AS (
 SELECT first_id id FROM pairs UNION SELECT second_id FROM pairs
)
SELECT l.ref,l.pence,count(*) AS postings,count(DISTINCT l.supplier) AS suppliers,
 CASE WHEN EXISTS (SELECT 1 FROM pairs p WHERE p.ref=l.ref AND p.pence=l.pence AND p.next_step='inspect linked credit')
 THEN 'inspect linked credit' ELSE 'check payment records' END AS action
FROM members m JOIN ledger l ON l.id=m.id
GROUP BY l.ref,l.pence;
SELECT * FROM review_groups ORDER BY ref;
