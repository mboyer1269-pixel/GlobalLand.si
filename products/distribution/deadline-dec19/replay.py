from pathlib import Path
import hashlib,subprocess,json,difflib,re,html,urllib.parse as url
from datetime import datetime
H=lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
assert H(Path('demo.py'))=='9481cff4006c257db10f34c45a56518c64b168660ea761bc344de8ed5479d3dd'
assert H(Path('demo.js'))=='f20d75654674d16cf49ba2cbfbbb74e35a9303c047cc75a236939a1685554257'
subprocess.run(['python3','demo.py'],check=True,capture_output=True,timeout=40)
data=json.loads(Path('results.json').read_text())
assert data['passed']==data['total']==63
cases={r['input']:r for r in data['rows']}
now='2026-12-07T17:00:00Z'
rows=[]
for s in ['2026-12-07T12:00:00+05:30','2026-12-07T12:00:00-05:00','2026-12-31T23:30:00-01:00','2026-12-07T12:00:00+05:60',None]:
 utc=None
 if s:
  r=cases[s]
  utc=r['py_strict_app']
  assert utc==r['js_strict_app']==r['expected_strict']
 delta=int((datetime.fromisoformat(utc)-datetime.fromisoformat(now)).total_seconds()) if utc else None
 rows.append([s,utc,delta])
assert [x[2] for x in rows]==[-37800,0,2100600,None,None]
p=Path('live.html')
assert H(p)=='7b01b53bd3f863eca9ac3fd36ae0a00043677a0a95436abfb0dd37653085fecc'
base=p.read_text()
link,=re.findall(r'href="(mailto:[^"]+)"',base)
u=url.urlsplit(html.unescape(link))
q=url.parse_qs(u.query)
assert u.path=='globalland@agentmail.to' and q['body'][0].startswith('Experiment: site:parser-parity-review\n') and q['subject']==['site:parser-parity-review interest']
def block(fr):
 title,lead,labels,missing,cta=(
 ('Une annonce OPEN est-elle encore valable ?','Cinq annonces fictives portent la mention OPEN. À 17 h UTC le 7 décembre 2026, les deux premières affichent midi. Le décalage change la décision. Les deux analyseurs corrigés donnent les mêmes résultats pour les quatre dates fournies.', ['Échéance dépassée de 10 h 30','Heure limite atteinte. Vérifier si la limite est incluse','Échéance future. Vérifier la demande auprès de la source','Décalage refusé. Faire confirmer la valeur','Date absente. Aucun calcul possible'], 'Sans date', 'Vos analyseurs divergent sur une date fictive ? <a href="'+link+'">Signaler le cas sans engagement</a> en précisant les deux langages et la taille approximative du code. Texte brut uniquement, sans pièce jointe ni code confidentiel. La date ne confirme aucune intention d’achat.') if fr else
 ('Is an OPEN listing still current?', 'All five fictional listings say OPEN. At 17:00 UTC on 7 December 2026, the first two deadlines both read noon. Their offsets change the decision. Both repaired parsers agree on all four supplied timestamps.', ['Elapsed by 10 hours 30 minutes','Exactly at cutoff. Check whether equality counts','Future deadline. Confirm the request at its source','Invalid offset. Ask the source to confirm','Missing deadline. No calculation possible'], 'No date', 'Do your parsers disagree on a fictional timestamp? <a href="'+link+'">Describe the discrepancy without commitment</a> with both languages and approximate line count. Plain text only, no attachments or confidential code. Timing alone cannot confirm buyer intent.'))
 items=''.join('<li><code>'+ (s or missing)+'</code>'+(' → <code>'+utc+'</code>' if utc else '')+' — '+label+'</li>\n' for (s,utc,_),label in zip(rows,labels))
 return '<section style="overflow-wrap:anywhere"><h2>'+title+'</h2>\n<p>'+lead+'</p>\n<ul>\n'+items+'</ul>\n<p>'+cta+'</p></section>\n'
new=base
edits=[]
for anchor,fr in [('<h2>Proposed service',False),('<p>Service propos',True)]:
 assert new.count(anchor)==1
 add=block(fr)
 new=new.replace(anchor,add+anchor)
 edits.append(add)
assert new.count(link)==3 and new.replace(edits[0],'').replace(edits[1],'')==base
Path('deadline.diff').write_text(''.join(difflib.unified_diff(base.splitlines(True),new.splitlines(True),'a/index.html','b/index.html')))
out=dict(observed_at=now,fictional=True,rows_input_utc_seconds_remaining=rows,baseline=H(p),candidate=hashlib.sha256(new.encode()).hexdigest(),reverse=True,identical_mailto_count=3,subject=q['subject'],checks=data['passed'],python=data['python'],node=data['node'],prior='feed-clock-dec18 tests update age. This tests deadline equality and missing deadlines separately.',limitations='No mail sent, deadline missing bypasses parsing, buyer status unknown. Private proposed insertion only.')
Path('evidence.json').write_text(json.dumps(out,indent=2))
print(out)