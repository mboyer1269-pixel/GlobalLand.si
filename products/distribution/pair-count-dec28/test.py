from pathlib import Path
import sqlite3,hashlib,json
p=Path('products/sites/sqlite-pair-count/')
sql=(p/'example.sql').read_text()
out=[]
for script,expected in [(sql,(6,4,4)),(sql.replace("'09','G'","'09','F'"),(5,4,3))]:
 db=sqlite3.connect(':memory:')
 setup,query=script.split('WITH edges AS')
 db.executescript(setup)
 row=db.execute('WITH edges AS'+query).fetchone()
 assert row==expected
 out.append(row)
html=(p/'index.html').read_text()
assert html.count('href="example.sql"')==2 and html.count('href="https://globalland-sqlite-statement-diagnostic.global-land.workers.dev/"')==2
print(json.dumps(dict(sqlite=sqlite3.sqlite_version,fictional=True,observed=out,sha256={f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in p.iterdir()}),indent=2))
