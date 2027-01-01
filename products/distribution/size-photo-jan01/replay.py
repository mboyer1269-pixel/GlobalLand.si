from pathlib import Path
import hashlib,subprocess,json,csv,tempfile
base=Path(__file__).resolve().parent
src=base.parent/'sku-overlap-jan01/served.py'
v=base.parent/'variant-jan01/verify_example.py'
digest=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert digest(src)=='ab5a7018ece8b84c442492289fb252cedb2189085042d4d9084afb21947c539e'
out={'fictional':True,'hashes':{p.name:digest(p) for p in (src,v,v.with_name('verify.py'))},'runs':[]}
with tempfile.TemporaryDirectory() as td:
 for first in ('small','large'):
  w=Path(td)/first
  w.mkdir()
  (w/'v.csv').write_text('style_id,title,color,size,sku,barcode,price\nR1,Round Rug,Sand,S,0001,2000000000015,40.00\nR1,Round Rug,Sand,L,0007,2000000000022,90.00\n')
  names=[first, 'large' if first=='small' else 'small']
  (w/'i.csv').write_text('style_id,color,position,url\n'+''.join(f'R1,Sand,{i},https://example.org/{n}.jpg\n' for i,n in enumerate(names,1)))
  def run(*args):
   return subprocess.run(['python3',*args],cwd=w,check=True,stdout=subprocess.PIPE,text=True).stdout
  run(src,'--variants','v.csv','--images','i.csv','--out','o.csv','--report','report.json')
  checks=json.loads(run(v,'v.csv','i.csv','o.csv'))
  with (w/'o.csv').open() as f: rows=list(csv.DictReader(f))
  actual={r['SKU']:r['Variant image URL'].split('/')[-1] for r in rows}
  assert sorted(r['Product image URL'].split('/')[-1] for r in rows)==['large.jpg','small.jpg']
  assert actual==dict.fromkeys(['0001','0007'],first+'.jpg')
  def diff(expected):return [k for k in expected if expected[k]!=actual[k]]
  distinct=diff({'0001':'small.jpg','0007':'large.jpg'})
  shared=diff({'0001':'small.jpg','0007':'small.jpg'})
  assert distinct==(['0007'] if first=='small' else ['0001'])
  assert shared==([] if first=='small' else ['0001','0007'])
  out['runs'].append(dict(first=first,actual=actual,distinct_mismatch=distinct,shared_small_mismatch=shared,verifier_exit=0,checks=checks))
(base/'results.json').write_text(json.dumps(out,indent=2))
print([(r['first'],r['distinct_mismatch'],r['shared_small_mismatch']) for r in out['runs']])