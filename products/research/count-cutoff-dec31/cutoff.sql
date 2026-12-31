WITH counts(bin,sku,n,t) AS (VALUES ('A','007',5,600),('B','007',3,600)),
books(bin,sku,n) AS (VALUES ('A','007',3),('B','007',5)),
moves(id,sku,src,dst,n,t) AS (VALUES ('T1','007','A','B',2,605)),
holds AS (
 SELECT 'duplicate count' reason FROM counts GROUP BY bin,sku HAVING count(*)>1
 UNION SELECT 'duplicate book' FROM books GROUP BY bin,sku HAVING count(*)>1
 UNION SELECT 'duplicate transfer' FROM moves GROUP BY id HAVING count(*)>1
 UNION SELECT 'ambiguous time' FROM moves m JOIN counts c ON c.sku=m.sku AND c.bin IN(m.src,m.dst) WHERE m.t=c.t
 UNION SELECT 'unmatched key' FROM counts c FULL JOIN books b USING(bin,sku) WHERE c.bin IS NULL OR b.bin IS NULL
 UNION SELECT 'unknown endpoint' FROM moves m LEFT JOIN counts a ON a.bin=m.src AND a.sku=m.sku LEFT JOIN counts z ON z.bin=m.dst AND z.sku=m.sku WHERE a.bin IS NULL OR z.bin IS NULL
), delta AS (
 SELECT c.bin,c.sku,c.n-b.n AS raw,coalesce(sum(CASE WHEN m.dst=c.bin THEN m.n ELSE -m.n END),0) AS net
 FROM counts c JOIN books b USING(bin,sku) LEFT JOIN moves m ON c.sku=m.sku AND c.bin IN(m.src,m.dst) AND m.t>c.t AND m.t<=615 GROUP BY c.bin,c.sku
)
SELECT 'HOLD',reason,NULL,NULL,NULL FROM holds
UNION ALL SELECT bin,sku,raw,net,raw+net FROM delta WHERE NOT EXISTS(SELECT 1 FROM holds);