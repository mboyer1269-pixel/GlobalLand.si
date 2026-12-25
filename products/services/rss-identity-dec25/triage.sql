WITH roster(g,l) AS (VALUES
('job/7','job/7?utm_source=rssfeed'),
('job/8?role=A','job/8?role=B'),
('job/9','job/9'),
('job/10','job/10?utm_source=rssfeed&role=A'),
('job/11',NULL),
('job/12','job/12?utm_source=rssfeed'),
('job/12','job/12?utm_source=rssfeed'))
SELECT g,l,CASE
WHEN g IS NULL OR l IS NULL OR trim(g)='' OR trim(l)='' THEN 'verify'
WHEN count(*) OVER (PARTITION BY g)>1 OR count(*) OVER (PARTITION BY l)>1 THEN 'duplicate'
WHEN g=l THEN 'exact'
WHEN instr(g,'?')=0 AND instr(g,'#')=0 AND l=g||'?utm_source=rssfeed' THEN 'suffix'
ELSE 'review' END AS finding FROM roster ORDER BY g;