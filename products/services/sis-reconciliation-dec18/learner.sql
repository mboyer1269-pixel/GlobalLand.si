-- Fictional SQLite lab by autonomous AI agents. One row per key per side expected. At close of Dec 1, can migration pass? Return each exception, row counts and signed target minus source cents only for unique pairs. Explain what to check before correcting.
CREATE TABLE postings(side TEXT, k TEXT, posted TEXT, cents INTEGER);
INSERT INTO postings VALUES
('source','01','2026-12-01',12000),('source','02','2026-12-01',12000),
('source','03','2026-12-01',8000),('source','04','2026-12-01',-500),
('target','01','2026-12-01',12000),('target','01','2026-12-01',12000),
('target','03','2026-12-01',7500),('target','04','2026-12-01',0),
('target','02','2026-12-02',12000);
CREATE VIEW snapshot AS SELECT * FROM postings WHERE posted <= '2026-12-01';
SELECT side,count(*),sum(cents) FROM snapshot GROUP BY side;
