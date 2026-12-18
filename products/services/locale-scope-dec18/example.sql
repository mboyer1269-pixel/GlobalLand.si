CREATE TABLE requested(id TEXT PRIMARY KEY NOT NULL,rev TEXT NOT NULL);
INSERT INTO requested VALUES ('001','a'),('002','a'),('003','a'),('004','a'),('005','a');
CREATE TABLE exported(id TEXT NOT NULL,rev TEXT NOT NULL,entry TEXT);
INSERT INTO exported VALUES ('001','a','11'),('001','a','12'),('003','b','13'),('004','a',NULL),('005','a','15'),('006','a','16');
WITH keys AS (SELECT id FROM requested UNION SELECT id FROM exported)
SELECT k.id,COUNT(e.id) AS records,COUNT(e.entry) AS candidates,
 CASE WHEN r.id IS NULL THEN 'unlisted'
 WHEN COUNT(e.id)=0 THEN 'absent'
 WHEN COUNT(e.id)>1 THEN 'review multiple'
 WHEN MIN(e.rev)<>r.rev THEN 'revision differs'
 WHEN COUNT(e.entry)=0 THEN 'no translation ID'
 ELSE 'one candidate' END AS triage
FROM keys k LEFT JOIN requested r ON k.id=r.id
LEFT JOIN exported e ON e.id=k.id
GROUP BY k.id,r.id,r.rev ORDER BY k.id;
