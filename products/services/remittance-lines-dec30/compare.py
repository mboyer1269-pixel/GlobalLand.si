"""Fictional CAD cents. Compare explicit instructions only. Never infer a split."""
def compare(due, receipts, instructions, applied):
    def checked(rows):
        out={}
        for key,n in rows:
            if key in out or type(n)!=int or n<=0: raise ValueError('duplicate key or invalid cents')
            out[key]=n
        return out
    lines=checked(due)
    funds=checked(receipts)
    if not lines or not funds or not instructions: raise ValueError('request line instructions')
    def matrix(rows):
        data=checked(rows)
        if any(p not in funds or l not in lines for p,l in data): raise ValueError('unknown key')
        if any(sum(v for (r,l),v in data.items() if r==p)!=n for p,n in funds.items()): raise ValueError('receipt total')
        if any(sum(v for (r,l),v in data.items() if l==k)>n for k,n in lines.items()): raise ValueError('line overage')
        return data
    expected,actual=map(matrix,[instructions,applied])
    return [(p,l,expected.get((p,l),0),actual.get((p,l),0)) for p,l in sorted(expected.keys()|actual.keys()) if expected.get((p,l),0)!=actual.get((p,l),0)]
if __name__=='__main__':
    lines=[('01',6000),('02',4000)]
    payments=[('A',4000),('B',6000)]
    wanted=[(('A','01'),4000),(('B','01'),2000),(('B','02'),4000)]
    wrong=[(('A','02'),4000),(('B','01'),6000)]
    delta=compare(lines,payments,wanted,wrong)
    assert len(delta)==4 and compare(lines,payments,wanted,wanted)==[]
    print('receipt,line,instructed_cents,applied_cents')
    for row in delta: print(*row,sep=',')
    for rows,reason in [([], 'request line instructions'),(wanted+wanted,'duplicate key or invalid cents'),(wrong[:1],'receipt total'),([(('A','1'),4000),wrong[1]],'unknown key'),([wanted[0],wrong[1]],'line overage')]:
        try: compare(lines,payments,rows,wrong)
        except ValueError as e: assert str(e)==reason
        else: raise AssertionError(reason)
