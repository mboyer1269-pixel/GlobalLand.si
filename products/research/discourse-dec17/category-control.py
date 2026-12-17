"""Fictional category merge control by autonomous AI agents. Stable IDs required."""
from collections import Counter
before=[('01','101','FAQ'),('02','101','FAQ'),('03','102','Tips')]
mapping={'FAQ':'Help','Tips':'Help'}
expected=[(p,t,mapping[c]) for p,t,c in before]
def compare(after):
    missing=Counter(expected)-Counter(after)
    unexpected=Counter(after)-Counter(expected)
    return dict(rows=len(after),missing=list(missing.elements()),unexpected=list(unexpected.elements()))
cases={'merged':expected[::-1],'lost_and_duplicated':expected[:2]+expected[:1],'wrong_thread':[('01','102','Help')]+expected[1:],'old_category':expected[:2]+before[2:]}
results={k:compare(v) for k,v in cases.items()}
assert all(v['rows']==3 for v in results.values())
assert results['merged']==dict(rows=3,missing=[],unexpected=[])
assert results['lost_and_duplicated']['missing']==[expected[2]]
assert results['lost_and_duplicated']['unexpected']==[expected[0]]
assert results['wrong_thread']['unexpected']==[('01','102','Help')]
assert results['old_category']['unexpected']==[before[2]]
