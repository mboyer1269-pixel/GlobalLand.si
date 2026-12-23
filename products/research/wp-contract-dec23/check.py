from pathlib import Path
import csv, re, json, hashlib, xml.etree.ElementTree as ET
p=Path(__file__).parent
root='https://www.vinyl-fencing.ca/'
assert {x.text for x in ET.parse(p/'index.xml').findall('./{*}sitemap/{*}loc')}=={root+k+'-sitemap.xml' for k in ('page','post')}
rows=[]
for k in ('page','post'):
 for x in ET.parse(p/(k+'.xml')).findall('./{*}url/{*}loc'):
  assert x.text.startswith(root)
  rows.append((k,x.text))
urls={u for _,u in rows}
assert len(rows)==len(urls)==43
pair={}
for slug in ('vinyl-fence-vs-wood','vinyl-fencing-versus-wood-fencing'):
 s=(p/(slug+'.html')).read_text()
 u=root+slug+'/'
 assert u in urls and re.findall('<link rel="canonical" href="([^"]+)"',s)==[u]
 pair[u]=re.findall('<title>(.*?)</title>',s)[0]
assert len(set(pair.values()))==2
with (p/'cutover.csv').open('w',newline='') as f:
 w=csv.writer(f)
 w.writerow(['source','old_url','observed_self_canonical_title','proposed_url','test_status','final_canonical','decision'])
 for k,u in rows:w.writerow([k,u,pair.get(u,''),u,'pending','','preserve separately' if u in pair else 'confirm'])
def compare(targets):
 return {'missing':sorted(urls-set(targets)),'new':sorted(set(targets)-urls),'duplicates':sorted(u for u in set(targets) if targets.count(u)>1)}
data=list(csv.DictReader((p/'cutover.csv').open()))
a,b=pair
base=[r['proposed_url'] for r in data]
assert len(base)==43 and not any(compare(base).values())
collision=compare([b if u==a else u for u in base])
assert collision==dict(missing=[a],new=[],duplicates=[b])
swap=compare(['https://example.org/placeholder/' if u==a else u for u in base])
assert swap['missing']==[a] and len(swap['new'])==1 and not swap['duplicates']
result={'observed':pair,'page_count':sum(k=='page' for k,u in rows),'post_count':sum(k=='post' for k,u in rows),'simulated':{'unchanged':compare(base),'merge':collision,'replacement':swap},'sha256':{f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in sorted(p.iterdir()) if f.suffix in ('.xml','.html','.csv')}}
(p/'proof.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n')
print((p/'proof.json').read_text())
