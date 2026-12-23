import csv,json,hashlib
from pathlib import Path
d=Path(__file__).parent
src=Path('products/research/merge-dec23/projects.json')
assert hashlib.sha256(src.read_bytes()).hexdigest()=='0cf96121eff5661a03f331d86ab4577ca58472568f8612fa74fab1614ece3999'
x=next(a for a in json.loads(src.read_text())['result']['projects'] if a['id']==40873462)
assert 'Outside Top 10: Top 10 + R' in x['description'] and '8 runs per month' in x['description']
def select(top,r):
 if len(top)!=10 or len(set(top))!=10 or not r or not all(top):return 'incomplete',[]
 rank=top.index(r)+1 if r in top else None
 if rank is None:return 'outside',top+[r]
 if rank not in (1,2,3,5,10):return 'clarify',[]
 return 'ranked',top[:rank]
top=[str(i).zfill(3) for i in range(1,11)]
tests=[select(top,r) for r in top+['011']]
assert [len(v) for s,v in tests]==[1,2,3,0,5,0,0,0,0,10,11]
assert select(top[:3],'001')[0]==select(top[:9]+['001'],'001')[0]=='incomplete'
assert tests[-1][1]==top+['011']
rows=[['가상상점','Reference Product' if i=='003' else 'Higher-Ranked Product',str(j),'제품 '+i,'12000','0','0','unavailable','unavailable','unavailable','https://example.invalid/item/'+i,'fictional'] for j,i in enumerate(tests[2][1],1)]
f=d/'sample.tsv'
with f.open('w',encoding='utf-8',newline='') as out:csv.writer(out,delimiter=chr(9)).writerows([['Store Name','Product Type','Popularity Rank','Product Name','Selling Price (KRW)','Shipping Fee (KRW)','Review Count','Purchase Count','Registration Date','Rating','Product URL','Remarks']]+rows)
assert list(csv.reader(f.read_text(encoding='utf-8').splitlines(),delimiter=chr(9)))[1:]==rows and all(len(row)==12 for row in rows)
links={k:{row[10] for row in rows} for k in ['가방','여행']}
result=dict(project=x['id'],budget=x['budget'],currency=x['currency']['code'],tests=tests,per_keyword={k:len(v) for k,v in links.items()},unique_email_links=len(set.union(*links.values())))
assert list(result['per_keyword'].values())==[3,3] and result['unique_email_links']==3
(d/'counts.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
