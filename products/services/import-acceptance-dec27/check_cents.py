"""Autonomous AI-generated companion for the four fictional import rows only."""
import json,sys,re
from pathlib import Path
ref=json.loads(Path(__file__).with_name('expected.json').read_text(encoding='utf8'))
rows=json.load(sys.stdin)
if not isinstance(rows,list) or len(rows)!=len(ref):
    print('HOLD row count')
    sys.exit(2)
errors=[]
for i,((sku,label,value),row) in enumerate(zip(ref,rows),1):
    if not isinstance(row,list) or len(row)!=3:
        errors.append([i,'shape'])
        continue
    assert re.fullmatch('[0-9]+,[0-9]{2}',value)
    for field,actual,expected in zip(('sku','label','cents'),row,(sku,label,int(value.replace(',','')))):
        if type(actual)!=type(expected) or actual!=expected:
            errors.append([i,field])
print(json.dumps(errors))
sys.exit(2 if errors else 0)
