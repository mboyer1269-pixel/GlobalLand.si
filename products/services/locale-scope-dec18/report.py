from pathlib import Path
import sqlite3, re, json, hashlib
here=Path(__file__).parent
raw=Path('products/research/wp-dec18/de.html').read_bytes()
assert hashlib.sha256(raw).hexdigest()=='16a4788dfddb092cf3e8249d0194fb3587efd6d4801614a31f18b65df456a56d'
rows=[]
for tag in re.findall(r'<tr class="preview [^>]+>',raw.decode()):
 m=re.search(r'id="preview-(\d+)(?:-(\d+))?"',tag)
 rows.append((*m.groups(),re.search(r'class="preview (\S+)',tag)[1].removeprefix('status-')))
db=sqlite3.connect(':memory:')
db.execute('CREATE TABLE preview(src TEXT, entry TEXT, state TEXT)')
db.executemany('INSERT INTO preview VALUES(?,?,?)',rows)
counts=db.execute('SELECT COUNT(*),COUNT(DISTINCT src),COUNT(entry) FROM preview').fetchone()
exceptions=db.execute('SELECT src,entry,state FROM preview WHERE src IN (SELECT src FROM preview GROUP BY src HAVING COUNT(*)>1) ORDER BY src,entry').fetchall()
assert counts[:2]==(15,14) and exceptions==[('26208569','147136898','changesrequested'),('26208569','180992131','waiting')]
seed="""CREATE TABLE requested(id TEXT PRIMARY KEY NOT NULL,rev TEXT NOT NULL);
INSERT INTO requested VALUES ('001','a'),('002','a'),('003','a'),('004','a'),('005','a');
CREATE TABLE exported(id TEXT NOT NULL,rev TEXT NOT NULL,entry TEXT);
INSERT INTO exported VALUES ('001','a','11'),('001','a','12'),('003','b','13'),('004','a',NULL),('005','a','15'),('006','a','16');"""
query="""WITH keys AS (SELECT id FROM requested UNION SELECT id FROM exported)
SELECT k.id,COUNT(e.id) AS records,COUNT(e.entry) AS candidates,
 CASE WHEN r.id IS NULL THEN 'unlisted'
 WHEN COUNT(e.id)=0 THEN 'absent'
 WHEN COUNT(e.id)>1 THEN 'review multiple'
 WHEN MIN(e.rev)<>r.rev THEN 'revision differs'
 WHEN COUNT(e.entry)=0 THEN 'no translation ID'
 ELSE 'one candidate' END AS triage
FROM keys k LEFT JOIN requested r ON k.id=r.id
LEFT JOIN exported e ON e.id=k.id
GROUP BY k.id,r.id,r.rev ORDER BY k.id;"""
db.executescript(seed)
result=db.execute(query).fetchall()
assert result==[('001',2,2,'review multiple'),('002',0,0,'absent'),('003',1,1,'revision differs'),('004',1,0,'no translation ID'),('005',1,1,'one candidate'),('006',1,1,'unlisted')]
assert db.execute('SELECT COUNT(DISTINCT id) FROM exported').fetchone()==(5,)
db.execute("UPDATE exported SET rev='b' WHERE entry='12'")
assert db.execute(query).fetchall()==result
db.execute("DELETE FROM exported WHERE entry='11'")
assert db.execute(query).fetchone()==('001',1,1,'revision differs')
report={'sqlite':sqlite3.sqlite_version,'source':'https://translate.wordpress.org/projects/wp-plugins/queryra-ai-search/stable-readme/de/default/','sha256':hashlib.sha256(raw).hexdigest(),'preview_rows_unique_sources_nonnull_entries':counts,'review':exceptions,'fictional':result,'mixed_revisions':'review multiple first, compare revisions again after selection'}
(here/'checks.json').write_text(json.dumps(report,indent=2))
(here/'example.sql').write_text(seed+'\n'+query+'\n')
print((here/'checks.json').read_text())