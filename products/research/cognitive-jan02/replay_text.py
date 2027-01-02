from pathlib import Path
import tempfile,csv,json,subprocess,sys
base=Path(__file__).resolve().parent
fields=json.loads((base/'test.json').read_text())['header']
with tempfile.TemporaryDirectory() as d:
 root=Path(d)
 raw=root/'raw_outputs'
 raw.mkdir()
 rows=[[f'fixture-{i}','synthetic','2027-01-02',f'{i}.txt']+['fixture']*11 for i in range(8)]
 for i,row in enumerate(rows): (raw/row[3]).write_bytes(f'fixture {i}\nline two'.encode())
 def run():
  with (root/'comparison.csv').open('w',newline='') as f:
   w=csv.writer(f);w.writerow(fields);w.writerows(rows)
  r=subprocess.run([sys.executable,str(base/'check_text.py'),d],capture_output=True,text=True)
  assert r.returncode in (0,1),r.stderr
  return json.loads(r.stdout)
 clean=run()
 last=raw/'7.txt'
 last.write_bytes((raw/'0.txt').read_bytes())
 exact=run()
 last.write_bytes(last.read_bytes().replace(b'\n',b'\r\n'))
 converted=run()
 normalized=len({f.read_text(encoding='utf-8-sig').strip() for f in raw.iterdir()})
 assert not clean and exact and converted and normalized==7
 print(json.dumps(dict(synthetic=True,clean=clean,exact_duplicate=exact,newline_duplicate=converted,distinct_after_universal_newlines=normalized),indent=2))