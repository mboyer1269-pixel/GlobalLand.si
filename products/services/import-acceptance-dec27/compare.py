import json,sys
from pathlib import Path
expected=json.loads(Path(__file__).with_name('expected.json').read_text(encoding='utf-8'))
got=json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
if not isinstance(got,list) or len(got)!=len(expected):
 print('HOLD: expected four data rows')
 sys.exit(2)
diff=[]
for n,(a,b) in enumerate(zip(expected,got),1):
 if not isinstance(b,list) or len(b)!=3:
  diff.append([n,'row shape'])
 else:
  diff.extend([n,k] for k,x,y in zip(['sku','label','amount_text'],a,b) if x!=y)
print(json.dumps(diff))
sys.exit(2 if diff else 0)
