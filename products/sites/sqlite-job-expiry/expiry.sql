-- Fixed snapshot. Inputs are normalized UTC timestamps at second precision or NULL.
WITH listings(id,state,deadline_utc) AS (VALUES
 ('Pacta-161','open','2026-11-29T23:59:00Z'),
 ('control-boundary','open','2026-12-26T00:00:00Z'),
 ('control-unknown','open',NULL),
 ('control-future','open','2026-12-26T00:00:01Z'),
 ('control-closed','closed','2027-01-01T00:00:00Z'))
SELECT id FROM listings WHERE state='open' ORDER BY id;

-- Fixed snapshot. Inputs are normalized UTC timestamps at second precision or NULL.
WITH listings(id,state,deadline_utc) AS (VALUES
 ('Pacta-161','open','2026-11-29T23:59:00Z'),
 ('control-boundary','open','2026-12-26T00:00:00Z'),
 ('control-unknown','open',NULL),
 ('control-future','open','2026-12-26T00:00:01Z'),
 ('control-closed','closed','2027-01-01T00:00:00Z'))
SELECT id, CASE WHEN state IS NOT 'open' THEN 'hold-status'
 WHEN deadline_utc IS NULL THEN 'verify-deadline'
 WHEN deadline_utc <= '2026-12-26T00:00:00Z' THEN 'suppress-expired'
 ELSE 'verify-terms' END AS next_action FROM listings ORDER BY id;
