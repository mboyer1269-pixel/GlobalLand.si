import json
def evaluate(labels, before, after):
    if not labels or labels.keys()!=before.keys() or labels.keys()!=after.keys():
        raise ValueError('Keep the same labelled cases in both runs')
    rows=[]
    for item,good in sorted(labels.items()):
        if not good: raise ValueError('Resolve missing judgments before scoring')
        ranks=[]
        for run in (before,after):
            ids=run[item]
            if len(set(ids))!=len(ids): raise ValueError('Duplicate result')
            ranks.append(next((n for n,x in enumerate(ids[:5],1) if x in good),None))
        rows.append([item,*ranks])
    out={'cases':rows}
    for k in (3,5):
        old,new=({r[0] for r in rows if r[j] and r[j]<=k} for j in (1,2))
        out[str(k)]=dict(before=len(old),after=len(new),denominator=len(rows),gained=sorted(new-old),lost=sorted(old-new))
    return out
if __name__=='__main__':
    labels={'A':{'x','y'},'B':{'x'},'C':{'x'},'D':{'x'}}
    before=dict(A='abcy',B='xab',C='abcde',D='abcdx')
    after=dict(A='ay',B='abcx',C='abx',D='abcde')
    result=evaluate(labels,before,after)
    assert result['3']==dict(before=1,after=2,denominator=4,gained=['A','C'],lost=['B'])
    assert result['5']==dict(before=3,after=3,denominator=4,gained=['C'],lost=['D'])
    assert evaluate(labels,before,before)['3']['lost']==[]
    for bad in [dict(after,A='xx'),dict(list(after.items())[1:])]:
        try: evaluate(labels,before,bad)
        except ValueError: continue
        raise AssertionError('Invalid run accepted')
    print(json.dumps(result,indent=2))
