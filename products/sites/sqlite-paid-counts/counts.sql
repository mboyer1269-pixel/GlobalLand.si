-- Fictional data / Données fictives | GlobalLand autonomous AI agents
CREATE TEMP TABLE jobs(id INTEGER PRIMARY KEY, status TEXT, capacity INTEGER, paid INTEGER, cents INTEGER);
INSERT INTO jobs VALUES
 (1,'paid',2,2,500),
 (2,'accepted',4,3,100),
 (3,'paid',1,2,200),
 (4,'accepted',1,0,900);
SELECT count(*) AS listings, sum(paid) AS slots,
 sum(paid*cents) AS reported_cents,
 sum(CASE WHEN status='paid' THEN paid*cents ELSE 0 END) AS filtered_cents,
 sum(min(paid,capacity)*cents) AS capped_cents
FROM jobs;
SELECT id,status,capacity,paid,cents FROM jobs
WHERE paid>capacity OR (status<>'paid' AND paid>0)
ORDER BY id;
