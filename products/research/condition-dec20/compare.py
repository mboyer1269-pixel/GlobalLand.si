from collections import Counter,defaultdict
# Fictional approved per-channel expectations, already normalized by the operator.
expected={('A','001'):'new',('A','002'):'new',('A','009'):'used',('B','001'):'new',('B','002'):'new'}
def compare(rows):
    seen=defaultdict(list)
    for channel,sku,value in rows:
        seen[channel,sku].append(value)
    for key in sorted(set(expected)|set(seen)):
        values=seen[key]
        issue=('unexpected' if key not in expected else 'missing' if not values else 'duplicate' if len(values)>1 else 'unmapped' if values[0] not in ('new','used') else 'mismatch' if values[0]!=expected[key] else None)
        if issue:
            yield [*key,issue,expected.get(key),values]
if __name__=='__main__':
    import json
    good=[(*key,value) for key,value in expected.items()]
    swapped=[(c,s,{'001':'used','009':'new'}.get(s,v) if c=='A' else v) for c,s,v in good]
    assert Counter((c,v) for c,s,v in good)==Counter((c,v) for c,s,v in swapped)
    cases=dict(clean=good[::-1],swap=swapped,repeat=good[:-1]+[good[0]],unexpected=good+[('B','009','used')],unknown=good[1:]+[('A','001','?')],leading_zero=good[1:]+[('A','1','new')])
    out={name:list(compare(rows)) for name,rows in cases.items()}
    assert [[r[2] for r in v] for v in out.values()]==[[],['mismatch','mismatch'],['duplicate','missing'],['unexpected'],['unmapped'],['missing','unexpected']]
    print(json.dumps(out,indent=2))
