import json,sqlite3
db=sqlite3.connect(':memory:')
db.executescript('''
CREATE TABLE approved(id TEXT PRIMARY KEY, original TEXT, final TEXT);
INSERT INTO approved VALUES ('001','2026-12-31','2027-01-01'),('002','2027-01-01','2026-12-31'),('003','2026-12-20','2026-12-20');
CREATE TABLE observed(id TEXT, channel TEXT, shown TEXT);
INSERT INTO observed SELECT id,'PDF',original FROM approved;
INSERT INTO observed SELECT id,'CSV-linked image',final FROM approved;
''')
query='''WITH channels(c) AS (VALUES ('PDF'),('CSV-linked image')),
keys(id,c) AS (SELECT id,c FROM approved CROSS JOIN channels UNION SELECT id,channel FROM observed)
SELECT k.id,k.c,a.final,count(o.id),group_concat(o.shown),CASE
WHEN a.id IS NULL OR k.c NOT IN (SELECT c FROM channels) THEN 'extra'
WHEN count(o.id)=0 THEN 'missing'
WHEN count(o.id)>1 THEN 'ambiguous'
WHEN max(o.shown)=a.final THEN 'match'
WHEN max(o.shown)=a.original THEN 'old date'
ELSE 'review' END AS verdict
FROM keys k LEFT JOIN approved a ON a.id=k.id LEFT JOIN observed o ON o.id=k.id AND o.channel=k.c GROUP BY k.id,k.c ORDER BY k.id,k.c'''
def check():
 return list(db.execute(query))
before=check()
assert sorted(x[2] for x in before if x[1]=='PDF')==sorted(x[4] for x in before if x[1]=='PDF')
assert [(x[0],x[1]) for x in before if x[-1]!='match']==[('001','PDF'),('002','PDF')]
db.execute('UPDATE observed SET shown=(SELECT final FROM approved WHERE approved.id=observed.id)')
after=check()
assert len(after)==6 and all(x[-1]=='match' for x in after)
db.executescript('''DELETE FROM observed WHERE id='001' AND channel='PDF';
INSERT INTO observed VALUES ('002','PDF','2026-12-31'),('004','PDF','2026-12-31');
UPDATE observed SET shown=NULL WHERE id='003' AND channel='PDF';''')
exceptions=check()
assert [x[-1] for x in exceptions if x[1]=='PDF']==['missing','ambiguous','review','extra']
print(json.dumps(dict(sqlite=sqlite3.sqlite_version,columns=['id','surface','approved','count','observed','result'],before=before,corrected=after,exceptions=exceptions),indent=2))
