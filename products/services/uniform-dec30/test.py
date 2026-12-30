from pathlib import Path
import ast,csv,json,re,hashlib
p=Path('products/services/uniform-dec30')
src=ast.parse(Path('products/research/claim-dec30/sizes.py').read_text())
rows=ast.literal_eval(next(n.value for n in src.body if isinstance(n,ast.Assign) and n.targets[0].id=='rows'))
b=Path('products/sites/uniform-size-check/index.html').read_bytes()
t=b.decode()
tables=re.findall('<pre[^>]*>(.*?)</pre>',t,re.S)
assert len(tables)==2 and t.count('https://globalland-shopify-catalogue-example.global-land.workers.dev/')==2
assert 'duplicate SKU, barcode or color+size' in (p/'live.html').read_text()
r=json.loads((p/'stock.json').read_text())
for i,table in enumerate(tables):
 data=list(csv.reader(table.splitlines()))[1:]
 assert len(data)==len(rows)==4
 for (style,c,k,s,q),(sku,model,col,old,target,before,after) in zip(rows,data):
  assert (sku,model,col,old,int(before))==(k,{'Jacket':'Veste'}.get(style,style) if i else style,{'Green':'Vert','Blue':'Bleu'}[c] if i else c,s,q)
  assert target=={'Large':'L','s':'S'}.get(old,old)
 keys=[(a,b,d) for _,a,b,_,d,_,_ in data]
 assert keys[0]==keys[1] and len(set(keys))==3 and keys[2]!=keys[0]
 keys[1]=(*keys[1][:2],'S Slim')
 assert len(set(keys))==4
 before={x[0]:int(x[5]) for x in data}
 after={x[0]:int(x[6]) for x in data}
 assert sum(before.values())==sum(after.values())==19
 def diff():return [[k,v,after[k]] for k,v in before.items() if after[k]!=v]
 assert diff()==r['hold']['exceptions']==[['0001',4,6],['0002',6,4]]
 after.update({'0001':4,'0002':6})
 assert diff()==r['stock_matches']['exceptions']==[]
print(json.dumps(dict(sha256=hashlib.sha256(b).hexdigest(),languages=len(tables),groups=[3,4],totals=[19,19],stock_errors=[2,0],scope='fictional offline checks only')))
