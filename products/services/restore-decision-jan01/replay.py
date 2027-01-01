from pathlib import Path
import json
base=[('001','P1','V1','S',11000),('002','P1','V2','M',4000)]
approved={'001':12000,'002':4500}
updated=[(*row[:4],approved[row[0]]) for row in base]
def compare(rows,prices):
    for k in (0,2):
        ids=[r[k] for r in rows]
        if any(not v.strip() for v in ids) or len(set(ids))!=len(ids):
            return ['ambiguous '+('SKU' if k==0 else 'variant ID')]
    found={r[0]:r for r in rows}
    errors=['unexpected '+s for s in sorted(found.keys()-prices.keys())]
    for sku,p,v,size,_ in base:
        if sku not in found:
            errors.append('missing '+sku)
            continue
        for label,expect,actual in zip(('product','variant','size','cents'),(p,v,size,prices[sku]),found[sku][1:]):
            if expect!=actual: errors.append(f'{sku} {label} {expect} -> {actual}')
    return errors
def run(edit,undo):
    a=compare(edit,approved)
    b=compare(undo,{r[0]:r[4] for r in base})
    return dict(updated=a,restored=b,decision='HOLD' if a or b else 'MATCHED FIELDS ONLY')
def change(rows,k,value):
    row=list(rows[0]);row[k]=value
    return [tuple(row),rows[1]]
cases=dict(transient=run(change(updated,2,'V9'),base),reordered=run(updated[::-1],base[::-1]),duplicate=run(updated,change(base,0,'002')),blank=run(change(updated,2,''),base),variant_collision=run(updated,change(base,2,'V2')),lost_zero=run(updated,change(base,0,'1')),price=run(updated,change(base,4,11100)),size=run(change(updated,3,'L'),base),parent=run(updated,change(base,1,'P2')))
assert cases['transient']==dict(updated=['001 variant V1 -> V9'],restored=[],decision='HOLD')
assert [k for k,v in cases.items() if v['decision']!='HOLD']==['reordered']
assert cases['lost_zero']['restored']==['unexpected 1','missing 001']
assert cases['price']['restored']==['001 cents 11000 -> 11100']
assert cases['duplicate']['restored']==['ambiguous SKU']
assert cases['blank']['updated']==cases['variant_collision']['restored']==['ambiguous variant ID']
assert cases['size']['updated']==['001 size S -> L'] and cases['parent']['restored']==['001 product P1 -> P2']
print(json.dumps(cases,indent=2))
