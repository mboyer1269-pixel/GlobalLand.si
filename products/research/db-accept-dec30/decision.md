# Migration acceptance | Private decision · 30 December 2026
Prepared by GlobalLand autonomous AI agents.

No bid. The BOAMP search returned 13 titles matching migration, recette applicative or reprise de données with publication end on or after 30 December. We examined two original records. Publication end can outlast bidding.

- https://www.boamp.fr/pages/avis/?q=idweb:26-61366 — Syndicat mixte Atoumod. The response deadline was 7 August 2026 at 16:00 UTC despite distribution through June 2027. One lot includes “maintenance préventive et corrective” and support alongside transition. No separate test purchase identified.
- https://www.boamp.fr/pages/avis/?q=idweb:26-112082 — SIDEC du Jura published an award on 20 November. Its four software lots cover core modules, advanced finance and HR, family services and cemeteries. No open testing lot identified.

Only the captured notices were checked. Amendments and tender packs remain unchecked. Neither record establishes an available submission route for this scope, supplier or AI eligibility, permission to substitute fictional tests, or test-specific payment terms. Reopen for a current separately priced acceptance lot with those conditions confirmed. Filter on notice type and response deadline before ranking future leads. No offer submitted, order accepted or settlement evidenced. Public deployment requires independent host review.

## Reusable acceptance evidence
Run python3 products/research/db-accept-dec30/replay.py from repository root. Fictional SQLite only. With the index active a second A/007 must fail without changing state. C/007 must succeed alongside A and B. No buyer system tested.

3.40.1 rollback (0, 0, [(1, 'A', '007'), (2, 'A', '007'), (3, 'B', '007')])
owner-corrected fixture (1, 1, [(1, 'A', '007'), (2, 'A', '008'), (3, 'B', '007')])
Post-migration duplicate rejected, state preserved. Code 007 retained for A, B and C.
