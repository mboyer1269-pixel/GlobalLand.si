from pathlib import Path
import subprocess,sys,json,tempfile
helper=Path('products/services/catalogue-qa/exact-discrepancy/compare_barcodes.py')
def valid(n):
 return len(n)==12 and n.isascii() and n.isdigit() and sum(int(x)*(1 if i%2==0 else 3) for i,x in enumerate(n[::-1]))%10==0
assert valid('036000291452') and not valid('036000291453')
# Fictional manufacturer mapping for B and C only
assigned={'B':'012345678905','C':'012345678912'}
before={'A':'012345678906',**assigned}
after={'A':before['A'],'B':before['C'],'C':before['B']}
with tempfile.TemporaryDirectory() as tmp:
 files=[]
 for name,rows in [('expected',before),('observed',after)]:
  f=Path(tmp)/(name+'.csv')
  f.write_text('SKU,Barcodes\n'+''.join(f'{k},{v}\n' for k,v in rows.items()))
  files.append(f)
 r=subprocess.run([sys.executable,helper,*files],capture_output=True,text=True)
 assert r.returncode==1
 diff=json.loads(r.stdout)
 assert diff==[dict(sku=k,field='Barcodes',expected=before[k],observed=after[k]) for k in 'BC']
 assert sorted(before.values())==sorted(after.values())
 result=[dict(sku=k,expected=before[k],observed=v,preserved=before[k]==v,checksum=valid(v),assignment=(assigned[k]==v if k in assigned else None)) for k,v in after.items()]
 assert [x['checksum'] for x in result]==[False,True,True]
 assert [x['assignment'] for x in result]==[None,False,False]
 print(json.dumps(result,indent=2))
