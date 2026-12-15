import csv,json,re,datetime,collections,pathlib
D=pathlib.Path(__file__).parent
def read(name):
 with (D/name).open(encoding='utf8',newline='') as f:return list(csv.reader(f,strict=True))
def check(source,out):
 errors=[]
 if source[0]!=out[0]:errors.append('header changed')
 counts=collections.Counter
 a,b=counts(map(tuple,source[1:])),counts(map(tuple,out[1:]))
 for k,n in (a-b).items():errors.append(['missing exact record',k,n])
 for k,n in (b-a).items():errors.append(['unexpected record',k,n])
 seen=set()
 for i,row in enumerate(out[1:],2):
  if not any(x.strip() for x in row):errors.append([i,'blank']);continue
  if len(row)!=4:errors.append([i,'width']);continue
  key,date,label,value=row
  if key in seen:errors.append([i,'duplicate ID',key])
  seen.add(key)
  if not re.fullmatch('[0-9]{4}',key) or not label.strip() or label.strip()!=label:errors.append([i,'text format'])
  try:
   if datetime.date.fromisoformat(date).isoformat()!=date:raise ValueError
  except ValueError:errors.append([i,'date format'])
  if not re.fullmatch(r'[0-9]+\.[0-9]{2}',value):errors.append([i,'number format'])
 return errors
a,b=read('source.csv'),read('delivery.csv')
h,x,y,z=b
cases={'delivered':b,'same_count_substitution':[h,x,x,z],'blank':b+[[]],'lost_zero':[h,['7']+x[1:],y,z],'invalid_date':[h,x,[y[0],'2026-02-30']+y[2:],z],'decimal':[h,x,y,z[:3]+['4.5']],'changed_label':[h,x,y,z[:2]+['Blue']+z[3:]],'source_duplicate':b+[x]}
r={k:check(v if k=='source_duplicate' else a,v) for k,v in cases.items()}
assert not r['delivered'] and all(r[k] for k in r if k!='delivered')
assert all(w in str(r[k]) for k,w in [('same_count_substitution','missing exact record'),('same_count_substitution','duplicate ID'),('blank','blank'),('source_duplicate','duplicate ID'),('decimal','number format'),('invalid_date','date format'),('lost_zero','text format')])
print(json.dumps(r,ensure_ascii=False,indent=1))
