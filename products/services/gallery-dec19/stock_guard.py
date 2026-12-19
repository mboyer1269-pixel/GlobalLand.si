"""Fictional one-of-a-kind stock reconciliation. No live store operations."""
from collections import Counter
import json

def compare(current,incoming):
    counts=Counter(k for k,q in incoming)
    prior=Counter(k for k,q in current)
    stock=dict(current)
    report=[]
    for k,q in incoming:
        if not isinstance(k,str) or not k or k!=k.strip() or counts[k]!=1 or prior[k]>1:
            decision='HOLD_IDENTIFIER'
        elif type(q) is not int or q not in (0,1):
            decision='HOLD_QUANTITY'
        elif k not in stock:
            decision='CONFIRM_NEW'
        elif type(stock[k]) is not int or stock[k] not in (0,1):
            decision='HOLD_BASELINE'
        elif stock[k]==0 and q==1:
            decision='HOLD_RELIST'
        elif stock[k]==q:
            decision='SAME'
        else:
            decision='PROPOSE_UNAVAILABLE'
        report.append((k,stock.get(k) if prior[k]==1 else None,q,decision))
    return report

if __name__=='__main__':
    baseline=[('007',0),('7',1),('008',1),('009',0)]
    batch=[('007',1),('7',1),('008',0),('010',1),('011',0),('011',1),(' 7',1),('012',2)]
    result=compare(baseline,batch)
    assert [r[-1] for r in result]==['HOLD_RELIST','SAME','PROPOSE_UNAVAILABLE','CONFIRM_NEW','HOLD_IDENTIFIER','HOLD_IDENTIFIER','HOLD_IDENTIFIER','HOLD_QUANTITY']
    assert compare(baseline,batch[::-1])==result[::-1]
    assert compare([('A',0),('A',1)],[('A',1)])[0][-1]=='HOLD_IDENTIFIER'
    assert compare([('A',None)],[('A',1)])[0][-1]=='HOLD_BASELINE'
    assert compare([('A',0)],[('A',True)])[0][-1]=='HOLD_QUANTITY'
    assert compare([('008',0)],[('008',0)])[0][-1]=='SAME'
    assert compare(baseline,[])==[]
    assert baseline[0]==('007',0)
    print(json.dumps({'fictional':True,'columns':['sku','current','incoming','decision'],'rows':result,'unchanged_absent':['009'],'checks_passed':8},indent=2))
