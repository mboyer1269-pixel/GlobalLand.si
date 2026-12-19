from rank import evaluate
import json

def compare(judgments, before, after):
    if not judgments or judgments.keys()!=before.keys() or before.keys()!=after.keys():
        raise ValueError('Unpaired queries')
    def valid(x):
        return isinstance(x,str) and x.strip() and x==x.strip()
    pending=[]
    for q,j in judgments.items():
        if not valid(q) or not isinstance(j,dict) or any(not valid(x) or type(v)!=bool for x,v in j.items()):
            raise ValueError('Invalid judgment')
        for run in (before,after):
            ids=run[q]
            if type(ids)!=list or not all(map(valid,ids)) or len(set(ids))!=len(ids):
                raise ValueError('Expected list of distinct text IDs')
        pending.extend([q,x] for x in sorted((set(before[q][:5])|set(after[q][:5]))-j.keys()))
    if pending: return {'hold_for_review':pending}
    return evaluate({q:{x for x,v in j.items() if v} for q,j in judgments.items()},before,after)

if __name__=='__main__':
    old={'boots':['001','002','003','004'],'coat':['010'],'hat':[]}
    new={'boots':['01','002','003','004'],'coat':['011','012','013','010'],'hat':['020','021']}
    j={'boots':{'001':False,'002':False,'003':False,'004':True},'coat':{'010':True,'011':False,'012':False,'013':False},'hat':{'020':False,'021':True}}
    hold=compare(j,old,new)
    assert hold=={'hold_for_review':[['boots','01']]}
    outcomes={}
    for verdict in (False,True):
        j['boots']['01']=verdict
        out=compare(j,old,new)
        assert out['3']==dict(before=1,after=1+int(verdict),denominator=3,gained=(['boots','hat'] if verdict else ['hat']),lost=['coat'])
        assert out['5']==dict(before=2,after=3,denominator=3,gained=['hat'],lost=[])
        outcomes[str(verdict)]=out
    for bad in ('010',['010','010'],[10],[' 010']):
        try: compare(j,old,dict(new,coat=bad))
        except ValueError: continue
        raise AssertionError(bad)
    del j['boots']['01']
    print(json.dumps(dict(before=old,after=new,initial_judgments=j,initial=hold,boots_01_relevant=outcomes),indent=2))
