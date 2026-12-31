from pathlib import Path
import tempfile,subprocess,json,sys
d=Path(__file__).resolve().parent
cases=json.loads((d.parent.parent/'research/referral-dec31/handoff.json').read_text())
img='style_id,color,position,url\nA,Red,1,https://example.org/a.jpg\n'
results=[]
for name,v,i in [('sku',cases[0]['input'],img),('trim',cases[0]['input'].replace(',sku\n',', sku \n'),img),('image',cases[1]['input'],img.replace('url\n','url,url\n').replace('jpg\n','jpg,https://example.org/b.jpg\n')),('clean',cases[1]['input'],img)]:
 with tempfile.TemporaryDirectory() as w:
  f=Path(w)
  (f/'v').write_text(v)
  (f/'i').write_text(i)
  r=subprocess.run([sys.executable,str(d/'transform.py'),'--variants','v','--images','i','--out','out','--report','report'],cwd=f,capture_output=True,text=True,timeout=5)
  if name=='clean':
   assert r.returncode==0 and (f/'out').read_bytes()==cases[1]['output'].encode() and json.loads((f/'report').read_text())['ok']
  else:
   assert r.returncode==1 and 'duplicate column' in r.stderr and not (f/'out').exists() and not (f/'report').exists()
  results.append([name,r.returncode,r.stderr.strip()])
(d/'result.json').write_text(json.dumps(results,indent=2))
print(results)
