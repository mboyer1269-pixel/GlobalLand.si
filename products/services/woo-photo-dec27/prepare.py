from pathlib import Path
import subprocess,sys,json,csv,io
root=Path(__file__).resolve().parent
checker=root.parent/'rug-manifest-dec27'/'check_manifest.py'
def prepare(keys,paths,approved,library,targets,galleries):
    r=subprocess.run([sys.executable,str(checker)],input=json.dumps(dict(skus=keys,photos=paths)),capture_output=True,text=True,check=False)
    assert r.returncode in (0,2),r.stderr
    issues=json.loads(r.stdout)
    if issues:return None,issues
    rows=[]
    for k in keys:
        path=next(p for p in paths if Path(p).stem==k)
        name=Path(path).name
        reason=('target SKU absent or ambiguous' if targets.count(k)!=1 else 'gallery requires separate review' if galleries.get(k)!=[] else 'primary not approved' if approved.get(k)!=path else 'library filename absent or ambiguous' if library.count(name)!=1 else '')
        if reason:issues.append(dict(sku=k,reason=reason))
        else:rows.append([k,name])
    if issues:return None,issues
    buf=io.StringIO()
    w=csv.writer(buf,lineterminator='\n')
    w.writerow(['SKU','Images']);w.writerows(rows)
    return buf.getvalue(),[]
keys=[f'{i:04d}' for i in range(1,201)]
paths=['stock/'+k+'.jpg' for k in keys]
approved=dict(zip(keys,paths))
library=[Path(p).name for p in paths]
base=dict(keys=keys,paths=paths,approved=approved,library=library,targets=keys,galleries={k:[] for k in keys})
holds={}
for case,changes,expected in [
('equal_count',dict(paths=paths[1:]+['archive/0007.JPG']),['missing JPG','multiple JPGs']),
('duplicate_key',dict(keys=keys+['0007']),['duplicate SKU']),
('lost_zeros',dict(targets=keys[:6]+['7']+keys[7:]),['target SKU absent or ambiguous']),
('secondary',dict(galleries={**base['galleries'],'0007':['detail.jpg']}),['gallery requires separate review']),
('no_consent',dict(approved={}),['primary not approved']*200),
('ambiguous_media',dict(library=library+['0007.jpg']),['library filename absent or ambiguous'])]:
    data,issues=prepare(**(base|changes))
    assert data is None and [i['reason'] for i in issues]==expected
    holds[case]=dict(rows_emitted=0,count=len(issues),examples=issues[:2])
data,issues=prepare(**base)
assert not issues and list(csv.reader(io.StringIO(data)))==[['SKU','Images']]+[[k,k+'.jpg'] for k in keys]
(root/'fictional.csv').write_text(data)
(root/'exceptions.json').write_text(json.dumps(holds,indent=2))
print('Fictional corrected rows',len(keys),data.splitlines()[7],holds['equal_count'],list(holds))