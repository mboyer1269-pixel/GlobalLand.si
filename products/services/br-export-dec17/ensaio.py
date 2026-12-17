import json,re
def make(root):
    assert re.fullmatch('[A-Z0-9]{12}',root) and root!='0'*12
    s=root
    for start in (5,6):
        weights=list(range(start,1,-1))+list(range(9,1,-1))
        assert len(weights)==len(s)
        r=sum((ord(c)-48)*w for c,w in zip(s,weights))%11
        s+=str(0 if r<2 else 11-r)
    return s
assert make('12ABC34501DE')=='12ABC34501DE35'
src=dict(zip('ABC',map(make,['01A234560001','01L234560001','012345670001'])))
assert src['A']!=src['B'] and src['A'][-2:]==src['B'][-2:]
def check(out):
    return {'divergencias':[k for k in src if src[k]!=out[k]],'distintos':len(set(out.values())),'digitos_ok':all(re.fullmatch('[A-Z0-9]{12}[0-9]{2}',v) and make(v[:12])==v for v in out.values()),'exportacao':out}
cases={'texto':check(src),'troca':check(dict(A=src['B'],B=src['A'],C=src['C'])),'so_numeros':check({k:re.sub('[^0-9]','',v) for k,v in src.items()})}
assert cases['texto']['divergencias']==[] and cases['texto']['digitos_ok']
assert cases['troca']['digitos_ok'] and cases['troca']['divergencias']==['A','B']
assert cases['so_numeros']['distintos']==2 and not cases['so_numeros']['digitos_ok']
print(json.dumps(cases,indent=2))
