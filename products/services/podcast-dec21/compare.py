from collections import Counter
import json
from pathlib import Path
def compare(before, after):
    # Pairs are (producer's permanent episode key, literal RSS guid).
    for label, rows in [('before',before),('after',after)]:
        for col, name in enumerate(('episode','guid')):
            counts=Counter(r[col] for r in rows)
            if any(not isinstance(k,str) or not k.strip() or k!=k.strip() or n!=1 for k,n in counts.items()):
                return {'decision':'clarify','snapshot':label,'field':name}
    a,b=map(dict,(before,after))
    if not a or set(a)!=set(b): return {'decision':'clarify','before_only':sorted(a.keys()-b.keys()),'after_only':sorted(b.keys()-a.keys())}
    delta=[dict(episode=k,original=a[k],candidate=b[k]) for k in sorted(a) if a[k]!=b[k]]
    return {'decision':'hold' if delta else 'unchanged','differences':delta}
if __name__=='__main__':
    old=[('S01E01','001A'),('S01E02','002B'),('S01E03','003C')]
    swap=[('S01E01','002B'),('S01E02','001A'),old[2]]
    assert sorted(g for k,g in old)==sorted(g for k,g in swap)
    cases={'reordered':old[::-1],'swapped':swap,'missing':old[:-1],'duplicate_guid':[old[0],('S01E02','001A'),old[2]],'duplicate_key':old+[old[0]],'blank':[('S01E01','')]+old[1:],'leading_zero_lost':[('S01E01','1A')]+old[1:],'case_change':[('S01E01','001a')]+old[1:]}
    result={k:compare(old,v) for k,v in cases.items()}
    assert [x['decision'] for x in result.values()]==['unchanged','hold']+['clarify']*4+['hold']*2
    assert len(result['swapped']['differences'])==2
    assert compare(old[::-1],swap[::-1])==result['swapped']
    assert compare([],[])['decision']=='clarify'
    print(json.dumps(result,indent=2))
