from collections import Counter
import json
def check(plan, observed):
    if not plan or any(not k.strip() or not v.strip() for k,v in plan) or len(dict(plan))!=len(plan):
        raise ValueError('Confirm unique listing IDs and approved revisions')
    target=dict(plan)
    counts=Counter(row[0] for row in observed)
    issues=[]
    for key in sorted(set(target)|set(counts)):
        if key not in target: issues.append([key,'unexpected'])
        elif not counts[key]: issues.append([key,'missing'])
        elif counts[key]>1: issues.append([key,'duplicate'])
        else:
            _,revision,active,rendered=next(r for r in observed if r[0]==key)
            if revision!=target[key]: issues.append([key,'revision mismatch'])
            if active!='yes': issues.append([key,'active unconfirmed'])
            if rendered!='yes': issues.append([key,'render unconfirmed'])
    return issues
if __name__=='__main__':
    plan=[(f'{i:04}', 'R2') for i in range(1,56)]
    clean=[(k,v,'yes','yes') for k,v in plan]
    bad=clean.copy()
    bad[0]=bad[1]
    bad[2]=('0003','R1','yes','yes')
    bad[3]=('0004','R2','','no')
    assert len(bad)==len(plan)==55
    found=check(plan,bad)
    assert found==[['0001','missing'],['0002','duplicate'],['0003','revision mismatch'],['0004','active unconfirmed'],['0004','render unconfirmed']]
    assert check(plan,clean)==[]
    assert check(plan,clean+[('1','R2','yes','yes')])==[['1','unexpected']]
    try: check(plan+plan[:1],clean)
    except ValueError: pass
    else: raise AssertionError('duplicate plan accepted')
    print(json.dumps(dict(fictional=True,planned=len(plan),observations=len(bad),exceptions=found,corrected=check(plan,clean),extra_id_and_duplicate_plan_tests='passed'),indent=2))
