from collections import defaultdict
def exceptions(rows):
    by_game=defaultdict(list)
    seen=set()
    for w,t,o,h,f,a,td,fg,miss,p,r in rows:
        if (w,t) in seen or t==o:
            raise ValueError('Check duplicate team-week or self-match before pairing')
        seen.add((w,t))
        by_game[w,min(t,o),max(t,o)].append(p+r)
    if any(len(v)!=2 for v in by_game.values()):
        raise ValueError('Missing reciprocal record')
    return [[w,a,b,sum(v),sum(v)-60] for (w,a,b),v in sorted(by_game.items()) if sum(v)!=60]

if __name__=='__main__':
    from schedule import sample,check
    rows=sample(20)
    assert not exceptions(rows) and not check(11,rows)
    rows[0][10]+=1
    rows[2][10]-=1
    result=exceptions(rows)
    assert check(11,rows)==['match'] and result==exceptions(reversed(rows))==[[0,0,10,61,1],[0,1,11,59,-1]]
    for bad in (rows[1:],rows+rows[:1]):
        try: exceptions(bad)
        except ValueError: continue
        raise AssertionError('ambiguous pairing accepted')
    print(result)
