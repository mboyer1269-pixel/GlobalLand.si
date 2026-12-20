-- Fictional booking revisions. Arrival order differs from business order.
CREATE TABLE events(arrival INTEGER PRIMARY KEY, booking TEXT, revision INTEGER, state TEXT, cents INTEGER);
INSERT INTO events VALUES
 (1,'001',1,'active',8000),(2,'002',1,'active',8000),
 (3,'001',3,'cancelled',0),(4,'002',2,'cancelled',0),
 (5,'002',3,'active',8000),(6,'001',2,'active',8000),
 (7,'002',2,'cancelled',0);
CREATE TABLE target(booking TEXT PRIMARY KEY, revision INTEGER, state TEXT, cents INTEGER);
CREATE VIEW expected AS SELECT booking,revision,state,cents FROM events e
 WHERE revision=(SELECT max(revision) FROM events WHERE booking=e.booking)
 GROUP BY booking,revision,state,cents;
CREATE VIEW exceptions AS
 SELECT 'missing or changed' reason,* FROM (SELECT * FROM expected EXCEPT SELECT * FROM target)
 UNION ALL SELECT 'unexpected or stale',* FROM (SELECT * FROM target EXCEPT SELECT * FROM expected);
-- Faulty load takes last arrival for each booking
INSERT INTO target SELECT booking,revision,state,cents FROM events WHERE true ORDER BY arrival
 ON CONFLICT(booking) DO UPDATE SET revision=excluded.revision,state=excluded.state,cents=excluded.cents;
