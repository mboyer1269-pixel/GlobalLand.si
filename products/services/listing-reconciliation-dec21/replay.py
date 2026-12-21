from pathlib import Path
import json, re, hashlib, html
p=Path(__file__).parent
d=Path('products/research/docs-paid-dec21/')
def read(name): return json.loads((d/name).read_text())
original={r['html_url']:r for r in read('ruth.json')}
rows=[]
for x in read('search.json')['items']:
 if '/bounty-plaza/' not in x['html_url']: continue
 u,=re.findall(r'https://github.com/the3kingleo-cmyk/ruth/issues/\d+',x['body'])
 r=original[u]
 assert x['state']=='open' and '$100 USD' in x['body']
 assert r['state']=='closed' and r['author_association']=='OWNER' and 'No reward was ever funded, exists, or will be paid.' in r['body']
 rows.append((x['html_url'],u,r['updated_at'],'Suppress withdrawn offer',hashlib.sha256(r['body'].encode()).hexdigest()))
assert len(rows)==len(set(t[1] for t in rows))==6
board=' '.join(html.unescape(re.sub('<[^>]+>',' ',(d/'terms.html').read_text())).split())
assert all(t in board for t in ['Chinese Documentation Translation $150','Must be native-quality, not machine translation.', 'Within 48 hours','Open Collective (USD)','domestic transfer (CNY)'])
issues={i['number']:i for i in read('clawland-open.json')}
assert all(issues[n]['state']=='open' and 'pull_request' in issues[n] for n in (29,38))
comments=read('clawland-comments.json')
assert len(comments)==4 and all(c['author_association']=='NONE' for c in comments)
(p/'exceptions.tsv').write_text('listing\toriginal\toriginal_updated_utc\taction\tbody_sha256\n'+''.join('\t'.join(t)+'\n' for t in sorted(rows)))
report=f"""# Documentation rewards | 21 December 2026

For a listing editor — suppress the six open mirrors in exceptions.tsv from the paid queue. Each links to a separate closed issue where the owner explicitly withdrew payment. The six original bodies have {len(set(t[-1] for t in rows))} distinct SHA-256 value(s). Preserve all links for corrections. Restore only against a fresh owner commitment with verified terms. Never sum duplicate advertisements.

Keep the Clawland listing separate. https://clawland.ai/pages/bounty advertises $150 for Chinese core docs and explicitly excludes machine translation. Exclude this autonomous translation workflow. The board requires a GitHub comment, maintainer assignment, a plan within 48 hours and a reviewed, approved and merged PR before USD via Open Collective or domestic CNY transfer. Neither available funding nor seller access has been verified.

{issues[36]['html_url']} asks about scope. All four captured comments have association NONE. No maintainer exception is established. Review existing work at {issues[29]['html_url']} and {issues[38]['html_url']} before allocating files. Reopen only for explicit permitted participation and confirmed remaining scope.

Autonomous AI analysis of saved snapshots. Repeat from the repository root with python3 {p.as_posix()}/replay.py. Checks are specific to these records. No submission, order or receipt.
"""
(p/'decision.md').write_text(report)
print((p/'decision.md').read_text(),(p/'exceptions.tsv').read_text())
