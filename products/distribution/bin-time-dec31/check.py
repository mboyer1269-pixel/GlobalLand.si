from pathlib import Path
import hashlib,json,subprocess,sys,re,difflib
d=Path('products/distribution/bin-time-dec31')
s=Path('products/sites/sqlite-statement-diagnostic')
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
proof=json.loads((d/'proof.json').read_text())
out={}
for label,exe in [('served',d/'served.txt'),('staged',s/'local/diagnose.py')]:
 if label=='served': assert sha(exe)=='d141db09848dcea48449991a1c54b1bfdf9acee6069dc979e9bf4dabd95a56e7'
 data={}
 for name in ['case','control']:
  file=d/(name+'.json')
  r=json.loads(subprocess.check_output([sys.executable,'-I',str(exe),str(file)],timeout=6))
  assert r['expected_match'] and r['status']=='OK'
  for mode,run in r['runs'].items():
   assert not any(run.get(k) for k in ['error','seed_error','open_statements_after_run','close_rc'])
   data[name+' '+mode]=[st['rows'] for st in run['statements'] if st['executed']]
  data['sqlite']=r['sqlite_version']
 assert data==proof
 out[label]=[sha(exe),data]
print(out)
import tempfile,shutil
en=(d/'en.html').read_text()
fr=(d/'fr.html').read_text()
base=(s/'index.html').read_text()
live=(d/'live.html').read_text()
page=base
for anchor,block in [('<h2>Free test: diagnosis',en),('<p><strong>Test gratuit',fr)]:
 assert page.count(anchor)==live.count(anchor)==1
 page=page.replace(anchor,block+anchor)
assert page.replace(en,'').replace(fr,'')==base
with tempfile.TemporaryDirectory() as t:
 root=Path(t)/'copy'
 shutil.copytree(s,root)
 for old,new in [('case','short'),('control','even')]:
  target=root/('local/bin-'+new+'.json')
  assert not target.exists()
  shutil.copyfile(d/(old+'.json'),target)
  out[target.name]=sha(target)
 (root/'index.html').write_text(page)
 for block in (en,fr):
  links=re.findall('href="([^"]+)"',block)
  assert links==['local/bin-short.json','local/bin-even.json']
  for l in links:
   assert (root/l).is_file()
   assert json.loads(subprocess.check_output(['python3','diagnose.py',Path(l).name],cwd=root/'local',timeout=5))['expected_match']
 out['candidate']=sha(root/'index.html')
 out['baseline']=sha(s/'index.html')
 out['links_checked']=4
 out['reverse']=True
 (d/'home.diff').write_text(''.join(difflib.unified_diff(base.splitlines(True),page.splitlines(True),'a/index.html','b/index.html')))
(d/'integration.json').write_text(json.dumps(out,indent=2))
print(out['candidate'])
