from collections import Counter
import json

def compare(current,batch):
    counts=[Counter(k for k,v in rows) for rows in (current,batch)]
    old=dict(current)
    decisions=[]
    for k,images in batch:
        if not k or k!=k.strip() or any(c[k]>1 for c in counts): reason='HOLD_KEY'
        elif not images or any(not x.strip() for x in images) or len(set(images))!=len(images): reason='HOLD_IMAGES'
        elif k not in old: reason='CONFIRM_CREATE'
        elif old[k]==images: reason='SAME'
        elif set(old[k])==set(images): reason='REVIEW_ORDER'
        else: reason='REVIEW_MEMBERSHIP'
        decisions.append((k,reason))
    return decisions

if __name__=='__main__':
    current=[('007',['front','detail']),('7',['blue','back']),('009',['kept'])]
    batch=[('007',['detail','front']),('7',['blue','side']),('008',['new','detail'])]
    first=compare(current,batch)
    assert first==[('007','REVIEW_ORDER'),('7','REVIEW_MEMBERSHIP'),('008','CONFIRM_CREATE')]
    after=list({**dict(current),**dict(batch)}.items())
    rerun=compare(after,batch[::-1]);assert all(v=='SAME' for k,v in rerun) and dict(after)['009']==['kept']
    holds=compare(current,[('008',['x']),('008',['y']),(' 7',['x']),('010',['x','x']),('011',[])])
    assert [v for k,v in holds]==['HOLD_KEY']*3+['HOLD_IMAGES']*2
    assert compare(current+current,batch)[0][1]=='HOLD_KEY'
    print(json.dumps(dict(fictional=True,first=first,simulated_approved_rerun=rerun,holds=holds,omitted_009_preserved=True),indent=2))
