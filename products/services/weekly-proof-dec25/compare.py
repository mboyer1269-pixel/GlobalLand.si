from collections import Counter
import json

def compare(agreed,seen,complete=False):
    for rows in (agreed,seen):
        if not isinstance(rows,list) or any(type(r)!=tuple or len(r)!=2 or any(type(x)!=str or not x.strip() for x in r) for r in rows):
            raise ValueError('Use literal (issue, listing) pairs')
    a,b=Counter(agreed),Counter(seen)
    out=[]
    for k in sorted(a.keys()|b.keys()):
        x,y=a[k],b[k]
        flag='confirm roster' if x>1 else 'repeat in issue' if y>1 else 'present' if x==y else 'coverage unknown' if complete is not True else 'check omission' if x else 'check eligibility'
        out.append([*k,x,y,flag])
    return out

if __name__=='__main__':
    a=[('W1','007'),('W1','008'),('W2','009')]
    b=[('W1','007'),('W1','009'),('W2','008')]
    for i in (0,1):
        assert Counter(r[i] for r in a)==Counter(r[i] for r in b)
    result=compare(a,b,True)
    assert [r[-1] for r in result]==['present','check omission','check eligibility','check eligibility','check omission']
    assert sum(r[-1]=='coverage unknown' for r in compare(a,b))==4
    assert compare(a,a+[a[0]],True)[0][-1]=='repeat in issue'
    assert compare(a+a,a,True)[0][-1]=='confirm roster'
    assert len(compare([('W1','7')],[('W1','007')],True))==2
    print(json.dumps(result,indent=2))
