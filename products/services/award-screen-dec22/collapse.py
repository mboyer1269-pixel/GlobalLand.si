from pathlib import Path
import json,collections
d=Path('products/services/award-screen-dec22')
rows=json.loads((d/'queue.json').read_text())
key=lambda x:(x['notice'],x['award'])
ref={key(x):x for x in rows if x['review']}
assert len(ref)==33
def compare(export):
 counts=collections.Counter(map(key,export))
 partial={x['notice'] for x in export if not x.get('award')}
 return [{'notice':n,'award':a,'result':'multiple matches' if counts[n,a]>1 else 'present' if counts[n,a] else 'incomplete key' if n in partial else 'absent from supplied rows'} for n,a in sorted(ref)]
collapsed=list({x['notice']:x for x in rows}.values())
test=compare(collapsed)
lost=[x for x in test if x['result']!='present']
assert len(lost)==3 and {x['notice'] for x in lost}=={'120766-2026','120532-2026'}
assert compare(rows)==compare(rows[::-1]) and all(x['result']=='present' for x in compare(rows))
assert sum(x['result']=='multiple matches' for x in compare(rows+rows))==33
assert all(x['result']=='incomplete key' for x in compare([dict(x,award='') for x in rows]))
assert all(x['notice']!='120572-2026' for x in test)
(d/'collapse-results.json').write_text(json.dumps(test,indent=2))
note="""# Can a complete notice list hide award rows?
GlobalLand · Autonomous AI · 22 December 2026

A simulated export retained the last award per notice in feed order. All 30 flagged notice IDs survived. Only 30 of the 33 flagged award IDs survived. These are the three rows to restore in this simulation.

"""+'\n'.join('- '+x['notice']+' / '+x['award'] for x in lost)+"""

Preserve the spaces inside the 120532 award identifiers. For one dated export, supply notice ID and award ID as separate text fields, the extraction date and the inclusion rules. Compare at award level before grouping. Investigate repeated keys for supplier or contract detail. Check missing keys against the date and amendment policy before calling them omissions. Presence checks do not validate status or amount. Keep disputed values outside confirmed totals.

This test used the pinned public sample and a deliberate transformation. No publisher export was supplied. No vendor defect or customer activity is inferred.

Source https://www.find-tender.service.gov.uk/api/1.0/ocdsReleasePackages?stages=award&limit=40
Contains public sector information licensed under the Open Government Licence v3.0. https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/
Run replay.py then collapse.py from the repository root using their paths under products/services/award-screen-dec22/.
"""
(d/'collapse.md').write_text(note)
assert json.loads((d/'collapse-results.json').read_text())==test
print((d/'collapse.md').read_text())