import json
from collections import defaultdict
def review(invoices,payments):
    groups=defaultdict(lambda:[[],[]])
    for side,rows in enumerate((invoices,payments)):
        for i,(ref,currency,cents) in enumerate(rows,1):
            if type(cents)!=int or cents<=0 or currency not in ('CAD','USD') or type(ref)!=str: raise ValueError('Only positive integer cents and explicit CAD or USD supported')
            key=(ref,currency,None if ref.strip() else (side,i))
            groups[key][side].append(cents)
    out=[]
    for (ref,currency,missing),(due,paid) in groups.items():
        gap=sum(due)-sum(paid)
        flag='missing reference' if missing else 'one side absent' if not due or not paid else 'multiple invoices' if len(due)>1 else 'amount differs' if gap else 'split total agrees - check duplicates' if len(paid)>1 else 'single total agrees'
        out.append(dict(reference=ref,currency=currency,due=due,paid=paid,gap_cents=gap,review=flag))
    return out
if __name__=='__main__':
    invoices=[('001','CAD',10000),('2','CAD',6000),('2','CAD',4000),('','CAD',10000),('4','CAD',900),('5','CAD',600),('6','CAD',800)]
    payments=[('001','CAD',4000),('001','CAD',6000),('2','CAD',10000),('','CAD',10000),('4','USD',900),('5','CAD',599),('6','CAD',400),('6','CAD',400)]
    rows=review(invoices,payments)
    assert [x['gap_cents'] for x in rows]==[0,0,10000,900,1,0,-10000,-900]
    assert [x['review'].split()[0] for x in rows]==['split','multiple','missing','one','amount','split','missing','one']
    assert len(review([('001','CAD',1)],[('1','CAD',1)]))==2
    print(json.dumps(rows,indent=2))
