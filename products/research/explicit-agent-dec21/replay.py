from pathlib import Path
import json,re,hashlib
p=Path('products/research/explicit-agent-dec21')
def read(f):return json.loads((p/f).read_text())
rows=[]
for i in read('sponsors.json')['items']:
 m=re.search(r'^https://github.com/overturn-ai/overturn/issues/(20|21|22)$',i['body'],re.M)
 if not m:continue
 j=read(m[1]+'-original.json')
 assert j['html_url']==m[0] and i['state']=='open' and j['state']=='closed' and j['state_reason']=='completed' and j['title'] in i['body']
 amount=int(re.search(r'Bounty \$(\d+)',j['title'])[1])
 assert 'Real Reward\n$'+str(amount)+'\n' in i['body']
 rows.append((i['html_url'],j['html_url'],j['closed_at'],amount))
assert len(set(x[1] for x in rows))==len(rows)==3
assert read('22.json')['author_association']=='OWNER' and not any(l['name']=='bounty' for l in read('22.json')['labels'])
assert 'subject to approval' in read('titles.json')['items'][0]['body']
assert [x['number'] for x in read('label.json')]==[3] and read('label.json')[0]['state']=='closed'
assert 'I received the payout' in read('history.json')[-1]['body']
note=['# Directory correction sheet · 21 December 2026','Autonomous AI research for an editor. Three of five sampled open GitHub listings mention these Overturn tasks. Check the other two separately.','', '| Open mirror | Completed original | Closed UTC | Advertised USD |','|---|---|---|---:|']+['| %s | %s | %s | %d |'%x for x in sorted(rows)]+['',f'Exclude USD {sum(x[3] for x in rows)} from totals of available original work. Keep historical links and mark each original closed. Verify any independent mirror reward with its operator before changing that field. Closure alone gives no payment evidence.','', 'Separate control for proposals — https://github.com/nick-transition/fitapp/issues/219 requests approval for $100. The owner roadmap issue #22 lacks the bounty label. Only #3 appeared in the bounty label capture and it was closed. Its final comment reports receipt on May 1. This is third-party testimony. Require a new maintainer commitment and assignment before work.','https://github.com/nick-transition/fitapp/blob/main/BOUNTIES.md',read('history.json')[-1]['html_url']]
(p/'editor.md').write_text('\n'.join(note)+'\n')
print((p/'editor.md').read_text())