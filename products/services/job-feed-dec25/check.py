import json
base=dict(status='active',visible=True,width=116,height=23,label='Adzuna',target='http://www.adzuna.co.uk',gated=False,figures=False,full=False)
def check(x):
    out=[]
    if x['visible']:
        if x['status']=='closed': out.append('REMOVE')
        elif x['status']!='active': out.append('VERIFY')
        if x['width']<116 or x['height']<23: out.append('SIZE')
        if x['label']!='Adzuna': out.append('LABEL')
        if x['target']!=base['target']: out.append('LINK')
        if x['gated'] or x['full']: out.append('LICENSE')
    if x['figures'] and 'LICENSE' not in out: out.append('LICENSE')
    return out or ['CLEAR']
cases=[({},'CLEAR'),({'status':'closed'},'REMOVE'),({'status':'closed','visible':False},'CLEAR'),({'status':'unknown'},'VERIFY'),({'width':115},'SIZE'),({'height':22},'SIZE'),({'label':''},'LABEL'),({'target':'https://example.invalid'},'LINK'),({'gated':True},'LICENSE'),({'full':True},'LICENSE'),({'figures':True,'visible':False},'LICENSE'),({'gated':True,'status':'closed','height':22},'REMOVE SIZE LICENSE')]
for changes,expected in cases:
    observed=check(base|changes)
    assert observed==expected.split()
    print(json.dumps([changes,observed],sort_keys=True))
