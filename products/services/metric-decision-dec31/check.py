from pathlib import Path
import sqlite3,json
base=Path('products/services/lesson-summary-dec31/')
db=sqlite3.connect(':memory:')
rows=db.execute((base/'control.sql').read_text().split('SELECT group_id')[0]+'SELECT * FROM sample').fetchall()
assert rows.count(('B','Absent',None))==1
rows[rows.index(('B','Absent',None))]=('B',None,None)
def report(rows):
 p=sum(s=='Present' for _,s,_ in rows)
 known=sum(s in ('Present','Absent') for _,s,_ in rows)
 missing=sum(s is None for _,s,_ in rows)
 total=known+missing
 return [p,known,missing,100*p/known if known else None,100*p/total if total else None,100*(p+missing)/total if total else None]
out={'fields':['present','recorded','pending','recorded_pct','minimum_pct','maximum_pct'],'fictional_rows':rows,'unresolved':report(rows)}
for status in ('Present','Absent'):
 out[status]=report([(g,s or status,v) for g,s,v in rows])
out['cancelled_only']=report([rows[-1]])
assert out['unresolved']==[3,4,1,75,60,80] and out['Present'][3]==80 and out['Absent'][3]==60 and out['cancelled_only'][3:]==[None]*3
assert json.loads((base/'pilot/result.json').read_text())['sqlite']['missing status']==[3,4,2.0,1]
print(json.dumps(out,indent=2))