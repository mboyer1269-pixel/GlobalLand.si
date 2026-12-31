from pathlib import Path
import json,sqlite3,itertools
p=Path(__file__).parent
db=sqlite3.connect(':memory:')
q=(p/'example.md').read_text().split('```sql')[1].split('```')[0]
base=db.execute(q).fetchall()
assert base==[('0007',1,'review',-2100),('0008',1,'review',2100),('0009',1,'match',0),('0010',1,'hold',None)]
test=q.replace('4500,4500,4500','?,?,?')
n=holds=0
for row in itertools.product([None,'','4500',45.5,0,4500],repeat=3):
 a,b,c=row
 got=db.execute(test,row).fetchall()[2]
 valid=all(type(x)==int for x in row)
 expected=('0009',int(b==c) if type(b)==type(c)==int else None,('match' if a==c else 'review') if valid else 'hold',c-a if valid else None)
 assert got==expected,(row,got,expected)
 n+=1
 holds+=int(not valid)
out=dict(sqlite=sqlite3.sqlite_version,fictional=True,cases=n,held=holds,baseline=base,blank_export=db.execute(test,(4500,4500,'')).fetchall()[2],zero_export=db.execute(test,(4500,4500,0)).fetchall()[2])
f=p/'results.json'
f.write_text(json.dumps(out,indent=2))
print(f.read_text())
