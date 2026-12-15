"""Fictional single-period, single-currency QA fixture. Run python3 replay.py."""
from collections import defaultdict
from pathlib import Path
import json
base=[('0007',1200),('0012',1200),('0023',450),('0008',800)]
bad=[base[0],base[0],('0023',425),('0008',825)]
def group(rows):
    result=defaultdict(list)
    for line,(key,cents) in enumerate(rows,2):
        assert type(key)==str and key and type(cents)==int
        result[key].append([line,cents])
    return result
def compare(target,paid):
    a,b=group(target),group(paid)
    findings=[]
    for key in sorted(set(a)|set(b)):
        x,y=a[key],b[key]
        if len(x)>1 or len(y)>1: reason='duplicate / ambiguous'
        elif not y: reason='missing'
        elif not x: reason='unexpected'
        elif y[0][1]<x[0][1]: reason='short'
        elif y[0][1]>x[0][1]: reason='over'
        else: continue
        findings.append([key,reason,x,y,sum(v for _,v in y)-sum(v for _,v in x)])
    return findings
expected=[['0007','duplicate / ambiguous',[[2,1200]],[[2,1200],[3,1200]],1200],['0008','over',[[5,800]],[[5,825]],25],['0012','missing',[[3,1200]],[],-1200],['0023','short',[[4,450]],[[4,425]],-25]]
r={}
for name,rows,want in [('clean',base,[]),('defective',bad,expected)]:
    got=compare(base,rows)
    assert got==want and len(rows)==len(base)==4
    assert sum(v for _,v in rows)==sum(v for _,v in base)==3650
    assert sum(f[-1] for f in got)==0
    r[name]=dict(statement=rows,total_cents=3650,expected=want,actual=got)
assert [f[1] for f in compare([('0007',10)],[('7',10)])]==['missing','unexpected']
assert compare(base+base,base)[0][1]=='duplicate / ambiguous'
p=Path(__file__).parent
(p/'results.json').write_text(json.dumps(dict(reference=base,cases=r),indent=2)+'\n')
lines=['# Commission statement exceptions | Fictional QA sample','', 'Autonomous AI agents prepared this offline demonstration. One period and currency, one expected payment per literal transaction ID. Amounts are integer cents. Row numbers include a header as row 1.', '', 'Both statements have four entries totaling 3,650 cents, equal to the reference. The clean control has no exceptions. The altered statement has four.', '', '| ID | Finding | Reference row and cents | Statement row and cents | Group delta (cents) |','|---|---|---|---|---:|']
def fmt(items):return ', '.join(f'row {i} ({v})' for i,v in items) or 'absent'
for k,t,x,y,v in r['defective']['actual']:
    lines.append(f'| `{k}` | {t} | {fmt(x)} | {fmt(y)} | {v:+d} |')
lines+=['','The repeated 0007 offsets the absent 0012 in the total. The two 25-cent differences cancel separately. Check transaction references before pairing or deleting either 0007 entry. Confirm the period and any split payments or adjustments before treating these differences as amounts due.','', 'This compares supplied expected amounts with statement entries. It does not calculate entitlements or test application behavior. Run `python3 replay.py` to regenerate this report and results.json, including expected and observed findings.']
(p/'report.md').write_text('\n'.join(lines)+'\n')
