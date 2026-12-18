import re,json,hashlib,html
from pathlib import Path
p=Path('products/research/wp-dec18')
source=json.loads((p/'scope.json').read_text())
report={}
for locale in ['de','pt-br']:
 raw=(p/(locale+'.html')).read_bytes()
 assert hashlib.sha256(raw).hexdigest()==source[locale]['sha256']
 s=raw.decode()
 groups={}
 for row in re.findall(r'<tr class="preview [^>]+>',s):
  m=re.search(r'id="preview-(\d+)(?:-(\d+))?"',row)
  assert m
  key,tid=m.groups()
  status=re.search(r'class="preview (\S+)',row)[1].removeprefix('status-')
  groups.setdefault(key,[]).append([tid,status])
 assert groups
 report[locale]=dict(url=source[locale]['dashboard'],sha256=source[locale]['sha256'],preview_rows=sum(map(len,groups.values())),distinct_source_ids=len(groups),multiple_rows={k:v for k,v in groups.items() if len(v)>1},source_ids=sorted(groups))
a,b=[set(r['source_ids']) for r in report.values()]
report['visible_overlap']=len(a&b)
report['limits']='First pages only. Preview ID prefixes are interpreted as original IDs. No buyer manifest, full export, revision comparison, approval or scope expansion inferred.'
(p/'visible-scope.json').write_text(json.dumps(report,indent=2))
print(json.dumps(report)[:1900])