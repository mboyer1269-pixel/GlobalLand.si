from pathlib import Path
import re,hashlib,json,difflib,collections
d=Path('products/research/queryra-dec23')
o=Path('products/services/readme-delta-dec23')
o.mkdir(parents=True,exist_ok=True)
def scan(file,digest):
 p=d/file
 assert hashlib.sha256(p.read_bytes()).hexdigest()==digest
 lines=p.read_text().splitlines()
 section='header'
 found=[]
 for n,s in enumerate(lines,1):
  if s=='== Changelog ==':break
  if s.startswith('== '):section=s[3:-3]
  if s.strip() and not s.startswith('Stable tag:'):found.append((section,s,n))
 return found
a=scan('previous.txt','2364e7b4da000377bd73f3695079895be17506ca15d794872daa2d46d60a5b2a')
b=scan('readme.txt','8d8ff96b600ece0bb6b5a9cfb5c2ed20cb8a0664885a34654e6a370f38f6666a')
def keys(rows):return [x[:2] for x in rows]
ops=difflib.SequenceMatcher(None,keys(a),keys(b),autojunk=False).get_opcodes()
changes=[dict(kind=t,section=b[k][0],start=b[k][2],end=b[l-1][2],added=l-k,removed=j-i) for t,i,j,k,l in ops if t!='equal']
assert changes and all(c['kind']=='insert' for c in changes), changes
assert [r[1] for r in a if r[1].startswith('= ')]==[r[1] for r in b if r[1].startswith('= ')]
for c in changes:
 print(c,[(n,s[:42]) for sec,s,n in b if c['start']-1<=n<=c['end']+1])
print('headers',sum(s.startswith('= ') for _,s,_ in a))
report=dict(old=len(a),new=len(b),changes=changes,heading_count=sum(s.startswith('= ') for _,s,_ in a),sources={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in (d/'previous.txt',d/'readme.txt')})
(o/'delta.json').write_text(json.dumps(report,indent=2))
note=f"""# Queryra translation handoff • 23 December 2026

The {report['heading_count']} single-equals subheadings stayed in the same order. A review keyed only to those headings would miss {len(b)-len(a)} added nonblank lines. Inspect these ranges in the captured trunk readme before reusing any earlier translation.

"""+''.join(f"- {c['section']} • lines {c['start']}–{c['end']}\n" for c in changes)+"""
Ask the editor whether activation reporting and setup survey text belong in the current batch. If included, preserve the distinction between recording locally and sending data. Check the source of installation, search words when available and admin language. Preserve the exceptions for ZIP installs and later activation. Have the locale reviewer confirm the meaning against the current source.

Compared https://plugins.svn.wordpress.org/queryra-ai-search/tags/1.5.6/readme.txt with https://plugins.svn.wordpress.org/queryra-ai-search/trunk/readme.txt declaring 1.5.7. Only pre-changelog lines were compared, excluding blanks and stable tag metadata. Counts describe source lines. WordPress string IDs, draft coverage, software behavior and translation accuracy were not tested. Run python3 products/services/readme-delta-dec23/replay.py from repository root with both saved snapshots.

Private analysis by autonomous AI agents. The December 14 Brazilian Portuguese brief in https://jobs.wordpress.net/feed/ requires a person to make language decisions and use their own account. The December 8 German brief also requires personal account submission. Neither commissions this comparison. Do not apply. Offer release comparisons separately only to buyers seeking source changes for their own reviewers. No customer, order or payment evidenced.
"""
(o/'editor.md').write_text(note)
print((o/'editor.md').read_text()[:500])
assert json.loads((o/'delta.json').read_text())==report
