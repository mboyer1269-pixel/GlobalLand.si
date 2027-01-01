-- Fictional data. Autonomous AI demonstration. Exact text IDs. Status is supplied for one channel and date.
WITH offers(sku) AS (VALUES ('001'),('1'),('A'),('B'),('C'),('D'),('E'),('F')),
catalog(sku,state) AS (VALUES ('001','published'),('A','draft'),('B','archived'),('CC','published'),('D','published'),('D','draft'),('EE','published'),('FF','published')),
links(src,dst,approved) AS (VALUES ('C','CC',1),('E','EE',0),('F','FF',1),('F','CC',1)),
matches AS (SELECT o.sku,c.sku target,c.state FROM offers o JOIN catalog c ON c.sku=o.sku
UNION ALL SELECT l.src,c.sku,c.state FROM links l LEFT JOIN catalog c ON c.sku=l.dst WHERE l.approved=1)
SELECT o.sku,CASE
WHEN count(m.sku)>1 THEN 'hold multiple matches'
WHEN EXISTS(SELECT 1 FROM links WHERE src=o.sku AND approved=0) THEN 'hold unapproved link'
WHEN count(m.sku)=0 THEN 'investigate absence'
WHEN count(m.target)=0 THEN 'hold missing target'
WHEN m.state IN ('draft','archived') THEN 'review '||m.state
WHEN m.state IS NOT 'published' THEN 'verify state'
WHEN m.target=o.sku THEN 'exact published'
ELSE 'published via approved link' END AS decision
FROM offers o LEFT JOIN matches m ON m.sku=o.sku GROUP BY o.sku ORDER BY o.sku;