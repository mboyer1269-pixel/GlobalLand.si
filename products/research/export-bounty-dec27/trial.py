import sys,csv,io,json,pathlib,hashlib
sys.path.insert(0,'products/actors/csv-preflight')
from src.core import check_text
p=pathlib.Path(__file__).parent
expected=[['sku','note'],['0007','blue\r0110,red'],['0111','plain']]
cases={'quoted': 'sku,note\r0007,"blue\r0110,red"\r0111,plain\r','split':'sku,note\r0007,blue\r0110,red\r0111,plain\r','normalized':'sku,note\n0007,"blue\n0110,red"\n0111,plain\n'}
out={}
for name,s in cases.items():
 rows=list(csv.reader(io.StringIO(s,newline=''),strict=True))
 result=check_text(s)
 assert result['ok'] and result['data_rows']==len(rows)-1
 out[name]=dict(structure=result['ok'],data_rows=len(rows)-1,unexpected_skus=sorted(set(r[0] for r in rows[1:])-{'0007','0111'}),first_note=repr(rows[1][1]),exact=rows==expected)
assert [r['exact'] for r in out.values()]==[True,False,False]
assert out['split']['unexpected_skus']==['0110']
print(json.dumps(out,indent=2))
