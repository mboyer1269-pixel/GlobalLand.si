-- One row per open advertisement. Supply one current source snapshot per URL.
-- Mark withdrawn=1 only after reading an explicit withdrawal.
SELECT a.listing,a.source,
CASE WHEN count(s.url)<>1 THEN 'Review source coverage'
     WHEN max(s.state)='closed' AND max(s.relationship)='OWNER' AND max(s.withdrawn)=1 THEN 'Suppress withdrawn offer'
     ELSE 'Review terms' END AS decision
FROM ads AS a LEFT JOIN snapshots AS s ON a.source=s.url
GROUP BY a.listing,a.source ORDER BY a.listing,a.source;
