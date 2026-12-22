from pathlib import Path
import csv,json,collections,sys
def check(rows,receipts):
    # This demonstration assumes one receipt per job and no batch payouts.
    key=lambda r:(r['board'],r['reference'])
    jobs=collections.Counter(map(key,rows))
    refs=collections.Counter(x['receipt'].strip() for x in receipts)
    results=[]
    for k in sorted(set(jobs)|set(map(key,receipts))):
        j=[x for x in rows if key(x)==k]
        rr=[x for x in receipts if key(x)==k]
        flags=[]
        if len(j)!=1: flags.append('unknown job' if not j else 'duplicate job')
        if len(rr)>1: flags.append('multiple receipts')
        if any(not x['receipt'].strip() for x in rr): flags.append('blank receipt')
        if any(refs[x['receipt'].strip()]>1 for x in rr): flags.append('reused receipt')
        if len(j)==1:
            a=j[0]
            if a['stage']=='settled' and not rr: flags.append('missing receipt')
            if a['stage']!='settled' and rr: flags.append('check stage')
            for f in ['currency','amount_minor']:
                if any(x[f]!=a[f] for x in rr): flags.append('check '+f)
        results.append(dict(job=k,review=flags or ['compare evidence independently' if rr else 'no settlement asserted']))
    return results
if __name__=='__main__':
    rows=list(csv.DictReader(Path(sys.argv[1]).read_text().splitlines()))
    assert [r['reference'] for r in rows]==['A01','A02','A03']
    r=dict(rows[2],receipt='R1')
    cases={'missing':[], 'aligned':[r], 'reuse':[r,dict(rows[1],receipt='R1')], 'offset':[dict(r,amount_minor='39'),dict(rows[1],amount_minor='71',receipt='R2')],'asset':[dict(r,currency='CAD')],'extra':[dict(r,reference='A04')]}
    out={n:check(rows,v) for n,v in cases.items()}
    assert out['missing'][2]['review']==['missing receipt']
    assert out['aligned'][2]['review']==['compare evidence independently']
    assert sum('reused receipt' in x['review'] for x in out['reuse'])==2
    assert sum('check amount_minor' in x['review'] for x in out['offset'])==2
    assert out['asset'][2]['review']==['check currency']
    assert out['extra'][3]['review']==['unknown job']
    print(json.dumps(out,indent=2))