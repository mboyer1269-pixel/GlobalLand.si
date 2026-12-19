import csv, json, hashlib, subprocess, sys, tempfile
from pathlib import Path
from vendor_guard import compare
here=Path(__file__).resolve().parent
site=here.parents[1]/'sites/shopify-catalogue-example'
fx=site/'fixtures'
def products(path):
    with path.open(newline='',encoding='utf-8-sig') as f:
        reader=csv.DictReader(f)
        fields=reader.fieldnames or []
        if len(set(fields))!=len(fields) or not {'URL handle','Title','Vendor'}<=set(fields):
            raise ValueError('Confirm generated file headers')
        rows=[]
        for row in reader:
            if None in row or None in row.values(): raise ValueError('Wrong field count')
            key=row['URL handle']
            if not key.strip() or key!=key.strip(): raise ValueError('Review handle')
            if not rows or key!=rows[-1]['Handle']:
                if not row['Title'].strip(): raise ValueError('Missing first row')
                rows.append({'Handle':key,'Vendor':row['Vendor']})
            elif row['Vendor'] or row['Title']: raise ValueError('Review continuation row')
        if not rows or len({r['Handle'] for r in rows})!=len(rows): raise ValueError('Empty or repeated group')
        return rows
def review(old,new,approved=()):
    if type(approved) not in (list,tuple,set,frozenset) or any(type(k)!=str or not k.strip() for k in approved):
        raise ValueError('Supply a collection of exact handles')
    findings=compare(old,new)
    candidates={k for k,reason in findings if reason=='confirm_before_overwrite'}
    if set(approved)-candidates: raise ValueError('Approval outside proposed clears')
    return compare(old,new,frozenset(approved))
if __name__=='__main__':
    expected=json.loads((here/'results.json').read_text())
    for name in ('transform.py','verify.py','verify_example.py','before-variants.csv','before-images.csv'):
        assert hashlib.sha256(((site if name.endswith('.py') else fx)/name).read_bytes()).hexdigest()==expected['hashes'][name]
    old=products(fx/'after-shopify.csv')
    result={}
    for mode in ('omitted','restored'):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            with (fx/'before-variants.csv').open(newline='') as f:
                reader=csv.DictReader(f)
                rows=list(reader)
                fields=[x for x in reader.fieldnames if mode=='restored' or x!='vendor']
            with (root/'input.csv').open('w',newline='') as f:
                w=csv.DictWriter(f,fields,extrasaction='ignore')
                w.writeheader()
                w.writerows(rows)
            def run(*args):
                return subprocess.run([sys.executable,*args],cwd=root,check=True,capture_output=True,text=True).stdout
            run(site/'transform.py','--variants','input.csv','--images',fx/'before-images.csv','--out','out.csv','--report','report.json')
            report=json.loads(run(site/'verify_example.py','input.csv',fx/'before-images.csv','out.csv'))
            assert report['failed']==[]
            path=root/'out.csv'
            assert hashlib.sha256(path.read_bytes()).hexdigest()==expected['tests'][mode]['output_sha256']
            new=products(path)
            findings=review(old,new)
            assert len(findings)==(2 if mode=='omitted' else 0)
            result[mode]=dict(rows=report['rows'],standard_failures=report['failed'],vendor_review=findings)
            if mode=='omitted':
                key=old[0]['Handle']
                bad=key+'-other'
                result['legacy_string']=compare(old,new,bad)
                assert result['legacy_string'][0]==[key,'approved_clear']
                for badarg in (bad,[bad],{key:False}):
                    try: review(old,new,badarg)
                    except ValueError: pass
                    else: raise AssertionError('Invalid approval accepted')
                result['rejected_invalid_approvals']=3
                result['fictional_one_clear']=review(old,new,[key])
                assert [v for _,v in result['fictional_one_clear']]==['approved_clear','confirm_before_overwrite']
    print(json.dumps(result,indent=2))
