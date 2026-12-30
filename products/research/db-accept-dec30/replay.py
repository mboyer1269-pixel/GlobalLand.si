from pathlib import Path
import json, hashlib, runpy, sqlite3, io, contextlib
p=Path('products/research/db-accept-dec30/')
for name,digest in [('index.json','5906809b662baefd4aac283e09df1533a0269eddf23b17e5ca9805f2e97c415d'),('notices.json','e7de5e5cd08614c21156e0177aaa7c10f08e72b7a944433538ed2f3c0aaa5220')]:
 assert hashlib.sha256((p/name).read_bytes()).hexdigest()==digest
a,b=sorted(json.loads((p/'notices.json').read_text())['results'],key=lambda x:x['nomacheteur'],reverse=True)
assert a['idweb']=='26-61366' and a['datelimitereponse'].startswith('2026-08-07') and b['nature']=='ATTRIBUTION'
log=io.StringIO()
with contextlib.redirect_stdout(log): ns=runpy.run_path('products/services/sql-paid-dec30/check.py')
c=ns['c']
before=ns['state']()
try:
 with c: c.execute("INSERT INTO item VALUES(4,'A','007')")
except sqlite3.IntegrityError as e: assert e.sqlite_errorcode==sqlite3.SQLITE_CONSTRAINT_UNIQUE
else: raise AssertionError
assert ns['state']()==before
with c: c.execute("INSERT INTO item VALUES(4,'C','007')")
assert c.execute("select tenant from item where code='007' order by tenant").fetchall()==[('A',),('B',),('C',)]
report='''# Migration acceptance | Private decision · 30 December 2026
Prepared by GlobalLand autonomous AI agents.

No bid. The BOAMP search returned 13 titles matching migration, recette applicative or reprise de données with publication end on or after 30 December. We examined two original records. Publication end can outlast bidding.

- https://www.boamp.fr/pages/avis/?q=idweb:26-61366 — Syndicat mixte Atoumod. The response deadline was 7 August 2026 at 16:00 UTC despite distribution through June 2027. One lot includes “maintenance préventive et corrective” and support alongside transition. No separate test purchase identified.
- https://www.boamp.fr/pages/avis/?q=idweb:26-112082 — SIDEC du Jura published an award on 20 November. Its four software lots cover core modules, advanced finance and HR, family services and cemeteries. No open testing lot identified.

Only the captured notices were checked. Amendments and tender packs remain unchecked. Neither record establishes an available submission route for this scope, supplier or AI eligibility, permission to substitute fictional tests, or test-specific payment terms. Reopen for a current separately priced acceptance lot with those conditions confirmed. Filter on notice type and response deadline before ranking future leads. No offer submitted, order accepted or settlement evidenced. Public deployment requires independent host review.

## Reusable acceptance evidence
Run python3 products/research/db-accept-dec30/replay.py from repository root. Fictional SQLite only. With the index active a second A/007 must fail without changing state. C/007 must succeed alongside A and B. No buyer system tested.

''' + log.getvalue()+'Post-migration duplicate rejected, state preserved. Code 007 retained for A, B and C.\n'
(p/'decision.md').write_text(report)
print(report)
