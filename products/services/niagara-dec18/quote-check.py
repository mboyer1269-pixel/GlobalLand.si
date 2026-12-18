from pathlib import Path
from tempfile import TemporaryDirectory
import json
from check import Page,scan,compare,base
class Counts(Page):
 def __init__(self):
  super().__init__()
  self.targets=[]
 def handle_starttag(self,t,attrs):
  super().handle_starttag(t,attrs)
  if t=='a':self.targets.append(dict(attrs).get('href'))
root=Path(__file__).resolve().parent
source=root.parents[1]/'research/wp-commission-dec18/home.html'
original=scan(source)
assert original==json.loads((root/'baseline.json').read_text())['baseline']
s=source.read_text()
quote=base+'free-quote/'
results=[]
with TemporaryDirectory() as td:
 f=Path(td)/'candidate.html'
 for n in (0,1,2):
  changed=s.replace('href="'+quote+'"','href="'+base+'contact-us/"',n)
  f.write_text(changed)
  b=scan(f);diff=compare(original,b)
  a=Counts();a.feed(changed);a.close()
  counts={base+x:a.targets.count(base+x) for x in ('vinyl-fencing/','/vinyl-fencing/','free-quote/')}
  assert list(counts.values())==[3,2,2-n]
  assert len(b['paths'])==24-int(n==2) and diff['links_to_review']==(['/free-quote/'] if n==2 else []) and not diff['changed_fields']
  results.append(dict(fictional_retargets=n,unique_paths=len(b['paths']),exact_href_counts=counts,baseline_comparison=diff))
(root/'quote-check.json').write_text(json.dumps(dict(home_sha256=original['sha256'],runs=results),indent=2)+'\n')