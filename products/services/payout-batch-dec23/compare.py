import json

def compare(summary, groups):
    # Normalized fictional inputs in cents. Group labels are supplied separately.
    keys=[r[0] for r in summary]
    if any(not k.strip() for k in keys) or len(set(keys))!=len(keys) or set(keys)!=set(groups):
        return 'hold for payout mapping'
    result=[]
    for k,day,c,total in summary:
        rows=groups[k]
        if not rows or any(currency!=c for currency,net in rows):
            return 'hold for missing rows or currency split'
        result.append([k,c,sum(net for currency,net in rows)-total])
    return result

s=[('A','2026-12-21','CAD',9000),('B','2026-12-21','CAD',6000)]
g={'A':[('CAD',10000),('CAD',-1200)],'B':[('CAD',6200)]}
assert sum(x[3] for x in s)==sum(n for rows in g.values() for c,n in rows)
bad=compare(s,g)
assert bad==[['A','CAD',-200],['B','CAD',200]]
clean=compare(s,{'A':[('CAD',10000),('CAD',-1000)],'B':[('CAD',6000)]})
assert clean==[['A','CAD',0],['B','CAD',0]]
mixed=compare(s,dict(g,B=[('USD',6200)]))
missing=compare(s,{'A':g['A']})
duplicate=compare(s+s,g)
assert all(x.startswith('hold') for x in (mixed,missing,duplicate))
print(json.dumps(dict(day_gap_cents=0,by_payout=bad,balanced=clean,mixed=mixed,missing=missing,duplicate=duplicate),indent=2))