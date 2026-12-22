from collections import Counter

def reconcile(reference,export):
    def keys(rows):
        result=Counter()
        invalid=[]
        for i,row in enumerate(rows,1):
            pair=tuple(row.get(k) for k in ('notice','award'))
            if any(not isinstance(v,str) or not v.strip() for v in pair):
                invalid.append(i)
            else:
                result[pair]+=1
        return result,invalid
    a,ai=keys(reference)
    b,bi=keys(export)
    return dict(missing=sorted(a.keys()-b.keys()),extra=sorted(b.keys()-a.keys()),retained=sorted(a.keys()&b.keys()),ambiguous=sorted(k for k in a.keys()|b.keys() if a[k]>1 or b[k]>1),invalid_reference=ai,invalid_export=bi)
