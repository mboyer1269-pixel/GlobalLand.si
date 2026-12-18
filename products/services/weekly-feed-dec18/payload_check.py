from compare import reconcile
from collections import defaultdict
import json

def check(manifest, rows):
    # Tuples contain the literal ID, revision, file label and agreed ordered fields.
    expected={}
    for k,v in manifest:
        if not k.strip() or not v.strip() or k in expected:
            raise ValueError('Check blank or repeated manifest keys and blank revisions')
        expected[k]=v
    groups=defaultdict(list)
    for k,v,part,fields in rows:
        if not all(t.strip() for t in (k,v,part)) or len(fields)!=2 or not all(isinstance(t,str) for t in fields):
            raise ValueError('Check row shape')
        groups[k].append((v,part,tuple(fields)))
    result=[]
    for k,status,rev,pairs in reconcile(expected,[(k,v,p) for k in groups for v,p,f in groups[k]]):
        if status=='identical_overlap':
            status='equal_fields_review_duplicate' if len({f for v,p,f in groups[k]})==1 else 'same_revision_field_conflict'
        if status!='matched':
            result.append(dict(id=k,reason=status,expected=rev,observed=sorted(groups[k])))
    return result

if __name__=='__main__':
    m=[('000003','r2')]
    a=('000003','r2','A',('EA','12'))
    b=('000003','r2','B',('EA','12'))
    c=('000003','r2','B',('EA','10'))
    assert reconcile(dict(m),[t[:3] for t in [a,b]])==reconcile(dict(m),[t[:3] for t in [a,c]])
    assert check(m,[a])==[]
    assert check(m,[a,c])==check(m,[c,a])
    assert check(m,[a,b])[0]['reason']=='equal_fields_review_duplicate'
    assert check(m,[a,c])[0]['reason']=='same_revision_field_conflict'
    for bad in [m+m,[('','r2')]]:
        try: check(bad,[a])
        except ValueError: pass
        else: raise AssertionError
    print(json.dumps({'equal':check(m,[a,b]),'conflict':check(m,[a,c]),'single_after_supplier_confirmation':check(m,[a])},indent=2))
