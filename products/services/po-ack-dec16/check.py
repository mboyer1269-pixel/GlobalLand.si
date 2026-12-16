from datetime import date
from collections import defaultdict
def reconcile(orders,replies):
    groups=[defaultdict(list),defaultdict(list)]
    for group,rows in zip(groups,(orders,replies)):
        for po,line,qty,day in rows:
            if not po.strip() or not line.strip() or type(qty)!=int or qty<=0: raise ValueError("Invalid key or quantity")
            group[po,line].append((qty,date.fromisoformat(day) if day else None))
    a,b=groups
    for k in sorted(a.keys()|b.keys()):
        x,y=a[k],b[k]
        if max(len(x),len(y))>1: issue="Review repeated lines or split promises"
        elif not x: issue="Reply without order line"
        elif not y: issue="No reply in supplied snapshot"
        else:
            (n,d),(m,e)=x[0],y[0]
            flags=[]
            if n!=m: flags.append(f"Quantity difference {m-n:+d}")
            if not e or not d: flags.append("Date incomplete")
            elif e>d: flags.append(f"Late by {(e-d).days} days")
            issue=", ".join(flags) or "Matches quantity and meets date"
        yield (*k,issue)
if __name__=="__main__":
    a=[("001",i,10,"2026-12-20") for i in ("01","02","03","04","05")]
    b=[("001",i,n,d) for i,n,d in [("01",10,"2026-12-20"),("02",8,"2026-12-22"),("04",5,""),("04",5,""),("05",10,""),("3",10,"")]]
    r=list(reconcile(a,b))
    assert r==list(reconcile(a[::-1],b[::-1]))
    assert [x[2] for x in r]==["Matches quantity and meets date","Quantity difference -2, Late by 2 days","No reply in supplied snapshot","Review repeated lines or split promises","Date incomplete","Reply without order line"]
    assert list(reconcile(a+a,b))[0][2].startswith("Review")
    for row in r: print(" | ".join(row))
