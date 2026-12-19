from collections import Counter
import json

def sample(n):
    data=[]
    for w in range(10):
        for a in range(n//2):
            b=n//2+(a+w)%(n//2)
            if w%2: a,b=b,a
            data.extend([[w,a,b,'H',17,13,2,1,0,18,12],[w,b,a,'V',13,17,2,0,1,15,15]])
    return data

def check(s,data):
    if not 11<=s<=100: raise ValueError(s)
    n=20 if s<=13 else 24 if s<=25 else 30
    games={(r[0],r[1]):r for r in data}
    errors=set()
    if len(games)!=len(data) or set(games)!={(w,t) for w in range(10) for t in range(n)}: errors.add('coverage')
    if Counter((r[1],r[3]) for r in data)!={(t,h):5 for t in range(n) for h in 'HV'}: errors.add('balance')
    if sum(r[9]+r[10] for r in data)!=300*n: errors.add('league')
    for w,t,o,h,f,a,td,fg,miss,p,r in data:
        other=games.get((w,o))
        if 7*td+3*fg-miss!=f: errors.add('formula')
        if not other or other[2]!=t or t==o or other[3]==h: errors.add('schedule')
        elif other[4:6]!=[a,f]: errors.add('mirror')
        if other and sum(other[9:])+p+r!=60: errors.add('match')
    return sorted(errors)

if __name__=='__main__':
    results={str(s):check(s,sample(n)) for s,n in [(11,20),(13,20),(14,24),(25,24),(26,30),(100,30)]}
    assert not any(results.values()),results
    for name,edits,expected in [('offset',[(0,10,13),(2,10,11)],['match']),('against',[(0,5,14)],['mirror']),('kick',[(0,8,1)],['formula']),('side',[(0,3,'V')],['balance','schedule']),('duplicate',[],['balance','coverage','league'])]:
        rows=sample(20)
        for i,k,v in edits: rows[i][k]=v
        if not edits: rows.append(rows[0])
        results[name]=check(11,rows)
        assert results[name]==expected,results
    print(json.dumps(results,indent=2))
