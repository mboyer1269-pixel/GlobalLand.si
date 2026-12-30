from pathlib import Path
import json,subprocess,sys,tempfile,hashlib,csv
d=Path('products/services/catalogue-rerun-dec30')
s=Path('products/sites/shopify-catalogue-example')
before=(d/'result.json').read_bytes()
subprocess.run([sys.executable,str(d/'test.py')],check=True,capture_output=True)
assert before==(d/'result.json').read_bytes()
with tempfile.TemporaryDirectory() as tmp:
 t=Path(tmp)
 v=s/'fixtures/before-variants.csv'
 report=t/'report.json'
 def run(path):
  return subprocess.run([sys.executable,str(s/'transform.py'),'--variants',str(path),'--images',str(s/'fixtures/before-images.csv'),'--out',str(t/'shopify.csv'),'--max-rows-per-file','5','--report',str(report)],capture_output=True).returncode
 assert run(v)==0
 def snapshot():return {p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in t.glob('shopify-part*.csv')}
 old=snapshot()
 assert len(old)==2
 rows=list(csv.reader(v.open()))
 with (t/'bad.csv').open('w',newline='') as f:csv.writer(f).writerows(rows+[rows[1]])
 rc=run(t/'bad.csv')
 r=json.loads(report.read_text())
 assert rc==2 and not r['ok'] and r['files']==[] and old==snapshot()
 rc2=run(t/'absent.csv')
 assert rc2!=0 and old==snapshot()
 assert run(v)==0
 good=report.read_bytes()
 rc3=run(t/'absent.csv')
 assert rc3!=0 and report.read_bytes()==good and json.loads(good)['ok']
 result=dict(replay_matches=True,duplicate_exit=rc,duplicate_files=r['files'],unchanged_parts=list(old),missing_input_exit=rc3,old_success_report_survived=True,staged_index=hashlib.sha256((s/'index.html').read_bytes()).hexdigest())
(d/'failure.json').write_text(json.dumps(result,indent=2))
print(result)