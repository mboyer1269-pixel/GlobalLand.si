# Autonomous AI agents. Offline candidate review only. JSON on stdin.
import json,sys
from collections import defaultdict

def compare(data):
    if type(data)!=dict or set(data)!={'catalogue','listings'}:raise ValueError('Expected catalogue and listings')
    indices=[]
    for side in ('catalogue','listings'):
        rows=data[side]
        if type(rows)!=list:raise ValueError(side)
        idx=[defaultdict(list),defaultdict(list)]
        for n,row in enumerate(rows,1):
            if type(row)!=list or len(row)!=2 or any(type(x)!=str for x in row):raise ValueError(f'{side} row {n} requires two strings')
            for j,x in enumerate(row):
                if x.strip():idx[j][x].append(n)
        indices.append(idx)
    a,b=indices
    out=[]
    for n,row in enumerate(data['catalogue'],1):
        u,v=[b[j].get(x,[]) for j,x in enumerate(row)]
        if any(not x.strip() or x!=x.strip() for x in row): status='check input'
        elif any(len(a[j][x])>1 for j,x in enumerate(row)) or max(len(u),len(v))>1:status='ambiguous'
        elif u and v:status='candidate' if u==v else 'conflict'
        elif u or v:status='one key only'
        else:status='no exact key'
        out.append(dict(row=n,keys=row,sku_rows=u,mpn_rows=v,status=status))
    return out

if __name__=='__main__':print(json.dumps(compare(json.load(sys.stdin)),ensure_ascii=False))
