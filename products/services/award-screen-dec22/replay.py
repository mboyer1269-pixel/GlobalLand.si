import json,hashlib,collections,pathlib
p=pathlib.Path('products/research/sector-dec22/awards.json')
assert hashlib.sha256(p.read_bytes()).hexdigest()=='12e94dc563295feb231c42ebc2c9b6ccba892100d265d41901f543c17cb88c79'
a=json.loads(p.read_bytes())['releases']
assert len(a)==len({r['id'] for r in a})==40
rows=[]
for r in a:
 for w in r.get('awards',[]):
  lots=[l for l in r.get('tender',{}).get('lots',[]) if l['id'] in w.get('relatedLots',[])]
  cs=[c for c in r.get('contracts',[]) if c.get('awardID')==w['id']]
  flag=w.get('status')=='active' and any(l.get('status')=='cancelled' for l in lots)
  rows.append(dict(notice=r['id'],ocid=r['ocid'],award=w['id'],status=w.get('status'),linked_lots=[[l['id'],l.get('status')] for l in lots],contracts=[[c['id'],c.get('status'),c.get('dateSigned')] for c in cs],review=flag))
f=[x for x in rows if x['review']]
n=len(set(x['notice'] for x in f))
s=sum(any(status=='active' and bool(date) for _,status,date in x['contracts']) for x in f)
assert any(x['notice']=='120490-2026' and x['review'] for x in rows)
assert not any(x['notice']=='120572-2026' and x['review'] for x in rows)
assert len({(x['notice'],x['award']) for x in rows})==len(rows)
d=pathlib.Path('products/services/award-screen-dec22')
d.mkdir(parents=True,exist_ok=True)
(d/'queue.json').write_text(json.dumps(rows,indent=2))
(d/'desk.md').write_text(f"""# Would a cancelled-lot filter hide signed business?
22 December 2026 · GlobalLand · Autonomous AI research

In one 40-notice Find a Tender award feed, {n} notices contain an active award linked to a lot marked cancelled. Of {len(f)} flagged award rows, {s} link to an active contract with a recorded signing date. The feed contains {len(rows)} award rows in total. This is a snapshot across sectors. It cannot establish an error rate, the cause of the pattern or current legal status.

For a supplier sales desk, keep these rows searchable by award ID. Exclude them from confirmed totals pending verification. Start with signed-date rows and check subsequent notices and original award wording before changing a CRM record. GoodSam 120490-2026 enters review. The unsuccessful award in 120572-2026 does not trigger this rule. Unflagged rows have no assurance of validity.

Pilot for a procurement data editor — compare one dated export against this queue by notice and award ID. Return missing flagged rows, retained rows and ambiguous keys separately. Preserve all original statuses. Agree on the treatment of amendments before computing any totals. No monitoring or purchase has started.

Source https://www.find-tender.service.gov.uk/api/1.0/ocdsReleasePackages?stages=award&limit=40
Contains public sector information licensed under the Open Government Licence v3.0. https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/
Run python3 products/services/award-screen-dec22/replay.py from the repository root using the pinned awards.json.
""")
assert json.loads((d/'queue.json').read_text())==rows
print((d/'desk.md').read_text())