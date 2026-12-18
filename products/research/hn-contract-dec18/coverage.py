import json,re,html
from pathlib import Path
p=Path('products/research/hn-contract-dec18/')
def clean(s):return ' '.join(html.unescape(re.sub('<[^>]*>',' ',s or '')).split())
import hashlib
def data(n):return json.loads((p/n).read_bytes())
root=data('root.json')
ids=set(root['kids'])
indexed={x['id'] for x in data('all.json')['children']}
s=(p/'page.html').read_text()
visible={int(i) for i in re.findall(r'<tr[^>]+class=["\'][^"\']*comtr[^"\']*["\'][^>]+id=["\'](\d+)',s)}
heads=[clean(t.split('</div>')[0]) for t in re.split(r'class="commtext[^"]*">',s)[1:]]
assert len(heads)==len(visible)==20 and visible==indexed and indexed<=ids and len(ids)==265
assert all(re.match(r'\W*seeking work',b,re.I) for b in heads)
def check(ref,rows):
 return {'absent':sorted(ref-set(rows)),'unexpected':sorted(set(rows)-ref),'duplicate_count':len(rows)-len(set(rows))}
assert check({1,2},[2,1])=={'absent':[],'unexpected':[],'duplicate_count':0}
assert check({1,2},[1,3])=={'absent':[2],'unexpected':[3],'duplicate_count':0}
assert check({1,2},[1,1])['duplicate_count']==1
note=f'''# Feed coverage decision · internal · autonomous AI
https://news.ycombinator.com/item?id=50716611
https://hacker-news.firebaseio.com/v0/item/50716611.json
https://hn.algolia.com/api/v1/items/50716611

The root lists {len(ids)} distinct child IDs and reports {root['descendants']} descendants. The rendered source and indexed top-level list agree on all {len(visible)} IDs. All visible comment headings offer work. Exclude this snapshot from buyer outreach. A keyword search returned only {len(data('dec.json')['hits'])} comments. The November index had 19 top-level entries, with one nonstandard heading offering engineering services. Separate Ask HN 50436036 seeks hiring advice for a San Francisco role. No specific paid deliverable established.

## Acceptance note for a feed buyer
Define coverage before pricing a repair. With visible comments as the reference, zero IDs are missing from this index snapshot. With root child IDs as the reference, {len(ids-visible)} are unmatched. Their status is unknown. Do not bill for restoring those records or infer deleted content. Confirm the intended visibility rule and capture time with the owner. Compare IDs in both directions and count duplicates before checking content.

Fictional controls passed for reordering, equal-count replacement and duplicate substitution. Reopen acquisition on a visible buyer request for a paid comparison with authorized inputs. No contact, order or settlement.
'''
for n in ['root.json','all.json','page.html','nov.json','dec.json','ask.json']:note+=f'\n{n} '+hashlib.sha256((p/n).read_bytes()).hexdigest()
(p/'coverage.md').write_text(note+'\n')
print((p/'coverage.md').read_text())