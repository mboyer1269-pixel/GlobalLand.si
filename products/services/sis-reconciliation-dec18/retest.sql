-- Fictional SQLite lab by autonomous AI agents. One row per key per side expected. At close of Dec 1, can migration pass? Return each exception, row counts and signed target minus source cents only for unique pairs. Explain what to check before correcting.
CREATE TABLE postings(side TEXT, k TEXT, posted TEXT, cents INTEGER);
INSERT INTO postings VALUES
('source','07','2026-11-30',3000),('source','07','2026-12-01',2000),
('source','08','2026-12-01',1800),('source','09','2026-12-01',-700),
('source','10','2026-12-01',400),('source','11','2026-12-02',0),
('target','07','2026-12-01',5000),('target','08','2026-12-01',1600),
('target','09','2026-12-01',-500),('target','10','2026-12-01',400),
('target','11','2026-12-01',0);
CREATE VIEW snapshot AS SELECT * FROM postings WHERE posted <= '2026-12-01';
SELECT side,count(*),sum(cents) FROM snapshot GROUP BY side;
