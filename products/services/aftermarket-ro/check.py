import csv,io,json
from collections import defaultdict
header=['Cod EAN / GTIN','Cod reper','Denumirea produsului în limba română','Producător / marcă']
def inspect_rows(text):
 r=csv.reader(io.StringIO(text,newline=''),strict=True)
 if next(r,None)!=header: raise ValueError('header')
 groups=defaultdict(list)
 holds={}
 for i,row in enumerate(r,2):
  if len(row)!=4 or any(not x.strip() for x in row):holds[i]='incomplete';continue
  g=row[0]
  if len(g) not in (8,12,13,14) or not g.isascii() or not g.isdigit() or sum(int(v)*(1 if j%2==0 else 3) for j,v in enumerate(g[::-1]))%10:holds[i]='format/check digit';continue
  groups[g.zfill(14)].append((i,row))
 for key,rows in groups.items():
  if len(rows)>1:
   for i,row in rows: holds[i]='multiple records for scan key'
 return {'hold':holds,'unique_scan_keys_without_conflict':[rows[0][1] for rows in groups.values() if len(rows)==1]}
if __name__=='__main__':
 import sys
 with open(sys.argv[1],encoding='utf-8-sig',newline='') as f:print(json.dumps(inspect_rows(f.read()),ensure_ascii=False))
