from pathlib import Path
import sqlite3,json,hashlib
p=Path('products/sites/sqlite-cost-coverage/')
d=Path('products/distribution/cost-coverage-dec29/')
db=sqlite3.connect(':memory:')
db.row_factory=sqlite3.Row
base=[dict(r) for r in db.execute(Path('products/services/line-cost-dec29/check.sql').read_text())]
assert [(r['sales'],r['cost']) for r in base[:3]]==[(2700,1800),(500,400),(800,None)]
sql=(p/'coverage.sql').read_text()
assert sql==(d/'coverage.sql').read_text()
rows=[dict(r) for r in db.execute(sql)]
assert rows==json.loads((d/'result.json').read_text())
assert [r['complete_pct'] for r in rows]==[30,45,None]
assert [r['covered_profit'] for r in rows]==[1200,1800,1000]
assert rows[2]['unsafe_pct']==25 and rows[2]['covered_pct']==31.25
live=(d/'live.html').read_bytes()
assert hashlib.sha256(live).hexdigest()=='1dbcaa64a3f399c03612ce1c999e342fc901727ed4889bfee83a0afc7bcd78db'
h=(p/'index.html').read_text()
assert h.count('href="coverage.sql"')==h.count('href="https://globalland-sqlite-statement-diagnostic.global-land.workers.dev/"')==2
print(json.dumps(dict(sqlite=sqlite3.sqlite_version,fictional=rows,hashes={f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in p.iterdir()}),indent=2))