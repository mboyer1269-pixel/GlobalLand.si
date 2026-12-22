-- SQLite. Use validated nonblank TEXT keys in both inputs. Preserve literal spaces.
WITH a AS (SELECT process,release,award,count(*) n FROM expected GROUP BY 1,2,3),
b AS (SELECT process,release,award,count(*) m FROM delivered GROUP BY 1,2,3),
k AS (SELECT process,release,award FROM a UNION SELECT process,release,award FROM b)
SELECT process,release,award,coalesce(n,0) source_rows,coalesce(m,0) export_rows,
CASE WHEN n IS NULL THEN 'extra' WHEN m IS NULL THEN 'missing' ELSE 'present' END coverage
FROM k LEFT JOIN a USING(process,release,award) LEFT JOIN b USING(process,release,award)
ORDER BY 1,2,3;
