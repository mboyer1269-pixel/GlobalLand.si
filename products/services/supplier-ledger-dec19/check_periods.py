import csv,json,sys
months=[f'{y}-{m:02d}' for y in range(2023,2027) for m in range(1,13) if (y,m)<=(2026,11)]
keys=[(s,m) for m in months for s in ('Statement','AP')]
assert len(keys)==94
def exceptions(rows):
    seen=set()
    issues=[]
    for s,m,state,n,proof in rows:
        k=s,m
        if k not in keys or k in seen: issues.append([s,m,'unexpected or duplicate'])
        seen.add(k)
        if not proof.strip() or not ((state=='active' and n.isascii() and n.isdigit() and int(n)>0) or (state=='confirmed_idle' and n=='0')):
            issues.append([s,m,'check evidence, status and count'])
    return issues+[[s,m,'missing'] for s,m in keys if (s,m) not in seen]
if __name__=='__main__':
    with open(sys.argv[1],encoding='utf-8-sig',newline='') as f:
        data=csv.reader(f,strict=True)
        if next(data,None)!=['source','month','status','row_count','evidence_locator']: sys.exit('Unexpected header')
        issues=exceptions(data)
    print(json.dumps(issues,indent=2))
    sys.exit(1 if issues else 0)
