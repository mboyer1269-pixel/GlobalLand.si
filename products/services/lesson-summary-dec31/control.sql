WITH sample(group_id,status,score) AS (VALUES
('A','Present',0),('A','Present',4),('A','Absent',NULL),('A','Cancelled',NULL),
('B','Present',NULL),('B','Absent',NULL),('C','Cancelled',NULL))
SELECT group_id, count(*) FILTER(WHERE status='Present') AS attended,
count(*) FILTER(WHERE status IN ('Present','Absent')) AS scheduled,
avg(CASE status WHEN 'Present' THEN 1.0 WHEN 'Absent' THEN 0.0 END) AS attendance,
avg(score) FILTER(WHERE status='Present') AS engagement
FROM sample GROUP BY group_id ORDER BY group_id;