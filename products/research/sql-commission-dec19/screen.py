import re,sys,json,collections,hashlib
from pathlib import Path
p=Path(sys.argv[1])
s=p.read_text()
links=set(re.findall(r'https://www\.peopleperhour\.com/freelance-jobs/[^"<> ]+?-(\d{7})"',s))
rows=re.findall(r'-(\d{7})","hourlie_id":\d+,"item_type":"job","item_state":"([^"]+)"',s)
if not links or len(rows)!=len(links) or set(dict(rows))!=links: raise ValueError('Incomplete or duplicated state data. Inspect manually.')
print(json.dumps(dict(source_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),counts=dict(collections.Counter(dict(rows).values())),verify_on_original=[k for k,v in rows if v=='open'],states=dict(rows)),indent=2))