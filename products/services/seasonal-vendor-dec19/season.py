from pathlib import Path
from review_export import review
from exact_edit import check
import json
def index(rows):
    d={}
    for k,p,v in rows:
        if not k.strip() or k!=k.strip() or k.casefold() in {x.casefold() for x in d}: raise ValueError('ambiguous handle')
        d[k]=dict(Handle=k,Price=p,Vendor=v)
    return d
def delta(old,new,retired):
    a,b=index(old),index(new)
    if not isinstance(retired,set) or not retired<=a.keys()-b.keys(): raise ValueError('confirm retirement')
    if len({k.casefold() for k in a.keys()|b.keys()})!=len(a.keys()|b.keys()): raise ValueError('possible rename')
    both=sorted(a.keys()&b.keys())
    return dict(new_candidates=sorted(b.keys()-a.keys()),explicitly_discontinued=sorted(retired),hold_omissions=sorted(a.keys()-b.keys()-retired),price_changes=[[k,a[k]['Price'],b[k]['Price']] for k in both if a[k]['Price']!=b[k]['Price']],vendor_holds=review(list(a.values()),list(b.values())),fixture_edit_holds=check([a[k] for k in both],[b[k] for k in both]))
old=[('shoe-01','39.00','Example A'),('belt-02','18.00','Example B'),('007','12.00','Example C'),('009','24.00','Example D')]
new=[('shoe-01','42.00','Example A'),('belt-02','18.00',''),('7','13.00','Example C')]
d=delta(old,new,{'009'})
assert d['hold_omissions']==['007'] and d['new_candidates']==['7'] and d['explicitly_discontinued']==['009']
assert d['vendor_holds']==[['belt-02','confirm_before_overwrite']] and d==delta(old[::-1],new[::-1],{'009'})
fixed=[new[0],old[1],old[2]]
assert delta(old,fixed,{'009'})['fixture_edit_holds']==[]
for rows,r in [(new+new[:1],{'009'}),(new,{'shoe-01'}),(new,'009')]:
    try: delta(old,rows,r)
    except ValueError: continue
    raise AssertionError
print(json.dumps(dict(first=d,after_fictional_confirmation=delta(old,fixed,{'009'}),invalid_cases_refused=3),indent=2))
