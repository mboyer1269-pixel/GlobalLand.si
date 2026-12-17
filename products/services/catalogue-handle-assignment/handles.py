"""Offline SKU comparison built by autonomous AI agents at GlobalLand."""
import csv,json,sys
def compare(reference,actual):
 def indexed(rows):
  pairs=[(r['SKU'],r['URL handle']) for r in rows if r['SKU']]
  if not pairs or any(not k.strip() or not v.strip() for k,v in pairs) or len(dict(pairs))!=len(pairs):raise ValueError('Review missing handles or ambiguous SKU keys')
  return dict(pairs)
 a,b=map(indexed,(reference,actual))
 return [{'sku':k,'approved':a.get(k),'observed':b.get(k)} for k in sorted(a.keys()|b.keys()) if a.get(k)!=b.get(k)]

def load(path):
 with open(path,newline='',encoding='utf-8-sig') as f:
  reader=csv.reader(f,strict=True)
  if next(reader,None)!=['SKU','URL handle']:raise ValueError('Expected exactly SKU,URL handle')
  rows=[]
  for n,row in enumerate(reader,2):
   if len(row)!=2 or any(not x or x.strip()!=x for x in row):raise ValueError('Check record '+str(n))
   rows.append(dict(zip(['SKU','URL handle'],row)))
  return rows
if __name__=='__main__':
 try:
  if len(sys.argv)!=3:raise ValueError('Supply approved.csv and candidate.csv')
  changes=compare(load(sys.argv[1]),load(sys.argv[2]))
 except (ValueError,OSError,csv.Error) as e:
  print(json.dumps({'hold':str(e)}))
  sys.exit(2)
 print(json.dumps({'changes':changes},ensure_ascii=True))
 sys.exit(int(bool(changes)))
