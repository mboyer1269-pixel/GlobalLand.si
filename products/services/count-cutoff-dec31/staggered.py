import json
from pathlib import Path
# Fictional whole units, one SKU 007. Minutes after 09:00 UTC on the same date.
def report(counts,move,book,posting=60):
    if move in [t for t,q in counts.values()] or move==posting: return 'HOLD: establish event order'
    if any(t>posting for t,q in counts.values()): return 'HOLD: count after posting'
    rows=[]
    for loc,delta in [('A',-2),('B',2)]:
        t,q=counts[loc]
        change=delta if t<move<posting else 0
        rows.append([loc,q,change,q+change,book[loc],q+change-book[loc]])
    return rows
book={'A':8,'B':7}
cases={'both_before':({'A':(10,10),'B':(15,5)},30),'source_before':({'A':(10,10),'B':(40,7)},30),'destination_before':({'A':(40,8),'B':(10,5)},30),'both_after':({'A':(40,8),'B':(45,7)},30),'short':({'A':(10,9),'B':(40,7)},30),'tie':({'A':(30,10),'B':(40,7)},30),'future_count':({'A':(61,8),'B':(40,7)},30)}
r={k:report(c,m,book) for k,(c,m) in cases.items()}
for k in ('both_before','source_before','destination_before','both_after'): assert [row[-1] for row in r[k]]==[0,0]
assert [row[2] for row in r['source_before']]==[-2,0]
assert [row[2] for row in r['destination_before']]==[0,2]
assert [row[-1] for row in r['short']]==[-1,0]
assert all(r[k].startswith('HOLD') for k in ('tie','future_count'))
out={'scope':'Independent fictional arithmetic reference only. One completed transfer, same unit, same UTC date, no other movements. No Odoo execution.','columns':['location','count','movement_after_local_count','rolled_count','posting_book','variance'],'cases':cases,'results':r}
Path(__file__).with_name('staggered.json').write_text(json.dumps(out,indent=2))
print(json.dumps(r))
