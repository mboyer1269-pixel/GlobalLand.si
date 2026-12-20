import csv,io,itertools,json
from pathlib import Path
rates=[('001','Wall board','m2',1200,True),('002','Wall board','m2',1400,True),('003','Trim','m',500,False)]
takeoff='line,code,item,unit,qty\nA,001,Wall board,m2,2\nB,,Wall board,m2,3\nC,003,Trim,m,4\n'
def evaluate(table,choices):
 pending=[]; subtotal=0
 for row in csv.DictReader(io.StringIO(takeoff)):
  key=row['line']
  found=[r for r in table if r[1:3]==(row['item'],row['unit']) and (not row['code'] or row['code']==r[0])]
  if key in choices:found=[r for r in found if r[0]==choices[key]]
  if len(found)!=1:pending.append([key,'confirm item',sorted(r[0] for r in found)])
  elif not found[0][4]:pending.append([key,'confirm price'])
  else:subtotal+=found[0][3]*int(row['qty'])
 return [subtotal,pending]
cases=[]
for choice,total in [(None,2400),('001',6000),('002',6600),('003',2400)]:
 runs=[evaluate(t,{} if choice is None else {'B':choice}) for t in itertools.permutations(rates)]
 assert all(x==runs[0] for x in runs) and runs[0][0]==total
 assert runs[0][1][-1]==['C','confirm price'] and len(runs[0][1])==(1 if choice in ('001','002') else 2)
 cases.append(dict(selection=choice,confirmed_subtotal_minor=total,holds=runs[0][1],orders=len(runs)))
print(json.dumps(cases,indent=2))