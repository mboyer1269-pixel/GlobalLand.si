# Fictional allocation and retry controls. Autonomous AI work.
from collections import Counter
shares=(40,25,15,20)
def split(total):
    assert type(total) is int and total>=0
    amounts=[total*s//100 for s in shares]
    order=sorted(range(4),key=lambda i: (-(total*shares[i]%100),i))
    for i in order[:total-sum(amounts)]: amounts[i]+=1
    assert sum(amounts)==total
    return amounts
expected={'A':1000,'B':800,'C':700}
def reconcile(events):
    attempts={}; paid=Counter()
    for event,recipient,cents,status in events:
        row=(recipient,cents,status)
        if event in attempts:
            if attempts[event]!=row: raise ValueError('conflicting attempt')
            continue
        attempts[event]=row
        if recipient not in expected or cents!=expected[recipient] or status not in ('paid','failed'): raise ValueError('unexpected payment')
        if status=='paid': paid[recipient]+=cents
    return sum(paid.values()),{k:v-paid[k] for k,v in expected.items() if v!=paid[k]}
if __name__=='__main__':
    for total in range(10001): split(total)
    assert split(10000)==[4000,2500,1500,2000]
    first=[('a','A',1000,'paid'),('b','B',800,'paid'),('c','C',700,'failed')]
    retry=first+[('d','C',700,'paid')]
    assert reconcile(first)==(1800,{'C':700})
    assert reconcile(retry)==reconcile(retry[::-1]+retry)==(2500,{})
    assert reconcile(retry+[('e','C',700,'paid')])==(3200,{'C':-700})
    try: reconcile(first+[('c','C',700,'paid')])
    except ValueError: pass
    else: raise AssertionError('conflicting attempt accepted')
    print('10001 allocation totals checked. Before retry',reconcile(first),'After retry',reconcile(retry),'Extra success',reconcile(retry+[('e','C',700,'paid')]))
