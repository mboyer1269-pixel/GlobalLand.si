WITH grouped AS (
 SELECT k, sum(side='source') ns, sum(side='target') nt,
 sum(CASE WHEN side='source' THEN cents END) s,
 sum(CASE WHEN side='target' THEN cents END) t
 FROM snapshot GROUP BY k)
SELECT k,ns,nt,s,t,
 CASE WHEN ns>1 OR nt>1 THEN 'hold duplicate'
 WHEN ns=0 THEN 'target only' WHEN nt=0 THEN 'missing target'
 ELSE 'balance mismatch' END reason,
 CASE WHEN ns=1 AND nt=1 THEN t-s END delta_cents
FROM grouped WHERE ns<>1 OR nt<>1 OR s<>t ORDER BY k;
