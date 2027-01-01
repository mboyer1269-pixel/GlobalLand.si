from pathlib import Path
import csv,json,hashlib
from collections import Counter
root=Path(__file__).resolve().parent
source=root.parent/'woo-photo-dec27'/'fictional.csv'
# Synthetic owner list generated independently of the import file.
approved={f'{i:04d}':f'{i:04d}.jpg' for i in range(1,201)}
before=[dict(SKU=k,ID=str(8000+i),Stock=str(i%9),Images='') for i,k in enumerate(approved)]
with source.open(newline='') as f:
    pairs=list(csv.DictReader(f))
assert len(pairs)==200 and {r['SKU']:r['Images'] for r in pairs}==approved
clean=[dict(row,Images=p['Images']) for row,p in zip(before,pairs)]
def compare(old,new,owner):
    issues=[]
    def flag(k,field,expected,seen):
        issues.append(dict(SKU=k,field=field,expected=expected,observed=seen))
    for name,rows in [('before',old),('after',new)]:
        for field in ('SKU','ID'):
            counts=Counter(r[field] for r in rows)
            for value,n in counts.items():
                if not value.strip() or n!=1: flag(None,name+' '+field,'unique nonblank',[value,n])
    if issues:return issues
    a,b=({r['SKU']:r for r in rows} for rows in (old,new))
    for k in sorted(set(a)|set(b)|set(owner)):
        if not k or k not in a or k not in b or not owner.get(k):
            flag(k,'membership',['before','after','approved'],[k in a,k in b,k in owner])
            continue
        if ',' in a[k]['Images']:flag(k,'prior gallery','no additional photos',a[k]['Images'])
        for field in ('ID','Stock','Images'):
            expected=owner[k] if field=='Images' else a[k][field]
            if b[k][field]!=expected:flag(k,field,expected,b[k][field])
    return issues
def edit(rows,changes):
    return [dict(r,**changes.get(i,{})) for i,r in enumerate(rows)]
swap=edit(clean,{0:dict(Images='0007.jpg'),6:dict(Images='0001.jpg')})
assert Counter(r['Images'] for r in swap)==Counter(r['Images'] for r in clean)
cases={'reordered':clean[::-1],'swap':swap,'stock':edit(clean,{0:dict(Stock='1')}),'id':edit(clean,{0:dict(ID='9000')}),'duplicate':edit(clean,{6:dict(SKU='0001')}),'lostZeros':edit(clean,{6:dict(SKU='7')}),'gallery':edit(clean,{0:dict(Images='0001.jpg, detail.jpg')})}
out={k:compare(before,v,approved) for k,v in cases.items()}
out['priorGallery']=compare(edit(before,{0:dict(Images='old.jpg, detail.jpg')}),clean,approved)
assert [len(v) for v in out.values()]==[0,2,1,1,1,2,1,1]
assert [i['SKU'] for i in out['swap']]==['0001','0007']
report=dict(fictional=True,source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),rows=len(clean),exceptions=out)
(root/'report.json').write_text(json.dumps(report,indent=2)+'\n')
print(len(clean),out['swap'],{k:len(v) for k,v in out.items()})
