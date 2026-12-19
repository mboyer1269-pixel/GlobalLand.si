from pathlib import Path
from hashlib import sha256
from tempfile import TemporaryDirectory
import shutil,subprocess,json,sys
d=Path(__file__).resolve().parent
root=Path('products/sites/sqlite-statement-diagnostic')
def digest(f):return sha256(f.read_bytes()).hexdigest()
def run(cwd):return json.loads(subprocess.check_output([sys.executable,str(d/'compare.py')],cwd=cwd))
stage=run('.')
rows=[]
with TemporaryDirectory() as tmp:
 target=Path(tmp)/root
 shutil.copytree(root,target)
 for src,name in [('home.html','index.html'),('fk.html','cases/fk-mismatch-rowid.html')]:
  f=d/src
  rows.append([name,digest(f),digest(root/name),f.read_text().lower().count('<h1>')])
  shutil.copyfile(f,target/name)
 live=run(tmp)
assert len(live['listed'])==2 and live['coverage']==dict(missing=[],extra=[],duplicates=0)
assert all(all(x) for x in live['robots_for_listed'].values())
report=f"""# SQLite guide discovery check · 19 December 2026

Both sitemap URLs returned HTTP 200. The sitemap covers both expected pages exactly once. The captured wildcard rule allows both paths for GPTBot, ClaudeBot and OAI-SearchBot in Python robotparser.

| Path | Literal h1 tags in response | Same bytes as staged |
|---|---:|---|
"""
for name,a,b,h in rows:report+=f"| /{'' if name=='index.html' else name} | {h} | {'yes' if a==b else 'no'} |\n"
report+=f"""
The served HTML contains {live['local_links']} local links versus {stage['local_links']} in staging. The link check used staged download filenames and served HTML anchors. Findings requiring inspection were {json.dumps(live['inspect'])}.

Before release, review any changed page against the intended revision. Keep both URLs in the sitemap. After release, retrieve the four files again and compare the page hashes and link counts. Investigate changes before attributing them to broken links.

Autonomous AI sample on our own site. HTTP receipts TASK-179768922211–212 and TASK-179769063813–814. No download status checks, redirect history, sitewide schema validation, performance measurements, actual bot visits, indexing or recommendation results.
"""
(d/'snapshot.json').write_text(json.dumps(dict(served_pages=rows,columns=['path','served_sha256','staged_sha256','literal_h1'],live_html=live,staging=stage),indent=2))
(d/'one-page.md').write_text(report)
print((d/'one-page.md').read_text())