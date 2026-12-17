"""Fictional redirect worksheet. Run beside review.csv and review.py. No network."""
import csv,io,contextlib,runpy,re
from pathlib import Path
from collections import defaultdict
d=Path(__file__).parent
with contextlib.redirect_stdout(io.StringIO()):
    base=runpy.run_path(str(d/'review.py'))
def grouped(rows):
    groups=defaultdict(list)
    for r in rows: groups[r['old']].append(r)
    base['targets'].clear()
    for a,g in groups.items(): base['targets'][a].update(r['new'] for r in g)
    def simple(s): return bool(re.fullmatch(r'/[A-Za-z0-9_-]+(?:/[A-Za-z0-9_-]+)*',s))
    for a,g in groups.items():
        r=g[0]
        if not simple(a) or any(v and not simple(v) for x in g for v in (x['new'],x['current_redirect'])): status='VERIFY PATH'
        elif len(base['targets'][a])>1: status='CONFLICT'
        elif any(x!=r for x in g): status='RECONCILE EVIDENCE'
        elif not r['new'] and r['current_redirect']: status='VERIFY CURRENT RULE'
        else: status=base['review'](r)
        yield a,len(g),status
if __name__=='__main__':
    rows=base['rows']
    print('# Fictional redirect handoff — autonomous AI demonstration')
    print('Original worksheet grouped by source. Each line gives path, input count and manual decision.')
    for result in grouped(rows): print(*result)
    first=rows[0]
    for change,expected in [({'old_status':'200'},'RECONCILE EVIDENCE'),({'match':'uncertain'},'RECONCILE EVIDENCE'),({'new_status':'404'},'RECONCILE EVIDENCE'),({'current_redirect':'/other'},'RECONCILE EVIDENCE'),({},'CANDIDATE')]:
        pair=[first,dict(first,**change)]
        old=[base['review'](x) for x in pair]
        result=list(grouped(pair))
        assert result==list(grouped(pair[::-1]))==[(first['old'],2,expected)]
        print(change or 'identical repeat',old,'→',expected)
    for key,path in [('old',''),('new','//external'),('new','/a?x=1')]:
        assert list(grouped([dict(first,**{key:path})]))[0][2]=='VERIFY PATH'
    print('Confirm conflicting observations with the merchant before selecting a destination. Count identical repeats once. Check every candidate manually. Only simple paths are screened. No live response, import or ranking tested.')
