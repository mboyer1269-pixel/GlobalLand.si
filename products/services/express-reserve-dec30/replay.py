import json
from pathlib import Path
def reserve(rows):
    seen={}
    paid=held=out=0
    for key,show,sku,kind,n in rows:
        if (show,sku)!=('A','007'): continue
        if key in seen:
            if seen[key]!=(kind,n): raise ValueError('conflicting replay')
            continue
        seen[key]=(kind,n)
        if kind=='paid': paid+=n
        elif kind=='refund': paid-=n
        elif kind=='pull': held+=n
        elif kind=='pickup': held-=n; out+=n
        elif kind!='stage': raise ValueError('unknown movement')
        if held<0 or paid<out: raise ValueError('reconcile source')
    return dict(net_paid=paid,handed_off=out,owed=paid-out,held=held,pull=max(0,paid-out-held))
def row(k,t,n): return (k,'A','007',t,n)
r=[row(1,'paid',6),row(2,'pull',6),row(3,'stage',2),row(4,'pickup',2),row(4,'pickup',2),row(5,'paid',3),row(6,'refund',2),('x','B','007','paid',10),('y','A','7','paid',9)]
results={name:reserve(r[:i]) for i,name in enumerate(['paid','reserved','staged','pickup','retry','late','refund','other_show','other_sku'],1)}
assert [(v['owed'],v['held'],v['pull']) for v in results.values()]==[(6,0,6),(6,6,0),(6,6,0),(4,4,0),(4,4,0),(7,4,3)]+[(5,4,1)]*3
try: reserve(r+[row(4,'pickup',3)])
except ValueError as e: assert str(e)=='conflicting replay'; results['conflict']=str(e)
else: raise AssertionError
Path(__file__).with_name('results.json').write_text(json.dumps(results,indent=2))
print(results)
