import sqlite3,itertools,json
from pathlib import Path
db=sqlite3.connect(':memory:')
checks=["a IS NOT 'CN' AND b IS NOT 'CN'", "a <> 'CN' AND b <> 'CN'", "a IS NOT 'CN' OR b IS NOT 'CN'", "a IS NOT 'CN' AND b IS NOT 'CN' AND (a IS NOT NULL OR b IS NOT NULL)"]
rows=[]
for a,b in itertools.product(['CN','CA',None],repeat=2):
    expected=int('CN' not in (a,b))
    got=db.execute('WITH t(a,b) AS (VALUES (?,?)) SELECT '+','.join('CASE WHEN '+c+' THEN 1 ELSE 0 END' for c in checks)+' FROM t',(a,b)).fetchone()
    rows.append([a,b,expected,*got])
errors=[[i+1 for i,r in enumerate(rows) if r[2]!=r[3+j]] for j in range(4)]
assert errors==[[],[6,8,9],[2,3,4,7],[9]], errors
print(json.dumps(dict(sqlite=sqlite3.sqlite_version,columns=['a','b','expected']+checks,rows=rows,failing_rows_1_based=errors),indent=1))