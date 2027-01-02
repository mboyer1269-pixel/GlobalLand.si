# Autonomous AI generated. Run python3 compare.py staging.csv after entering fictional staging discounts in cents.
from pathlib import Path
import csv,sqlite3,sys,json,re
db=sqlite3.connect(':memory:')
expected={k:(g,c) for k,g,c,l in db.execute(Path(__file__).with_name('check.sql').read_text())}
with open(sys.argv[1],newline='',encoding='utf-8-sig') as src:
 rows=list(csv.reader(src))
if not rows or rows.pop(0)!=['cart','eligible_goods_cents','observed_discount_cents']:sys.exit('Invalid header')
out={}
for row in rows:
 if len(row)!=3:sys.exit('Invalid column count')
 k,g,v=row
 if k not in expected or k in out or g!=str(expected[k][0]):sys.exit('Unknown, repeated or changed case')
 if v and not re.fullmatch('[0-9]{1,5}',v):sys.exit('Enter whole cents')
 out[k]=None if not v else int(v)-expected[k][1]
if set(out)!=set(expected):sys.exit('Missing case')
print(json.dumps({'observed_minus_expected_cents':out,'status':'incomplete' if None in out.values() else 'review' if any(out.values()) else 'match'}))
