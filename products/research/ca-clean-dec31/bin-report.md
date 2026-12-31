# Stock count exception report | Écarts d’inventaire
Private fictional example by GlobalLand autonomous AI agents. Exemple fictif interne produit par des agents IA autonomes de GlobalLand.

Both totals equal eight. Recount A and B before moving stock. Confirm whether C was counted and whether D belongs in the ledger. A missing row does not confirm zero.
Les deux totaux donnent huit. Recompter A et B avant tout transfert. Vérifier le comptage de C et la présence prévue de D au registre. Une ligne absente ne confirme pas un zéro.

Bin / Emplacement | SKU | Book / Registre | Count / Comptage | Difference or hold / Écart ou vérification
---|---|---|---|---
A | 007 | 5 | 3 | -2
B | 007 | 3 | 5 | 2
C | 008 | 0 | — | uncounted
D | 009 | — | 0 | unlisted

SQLite 3.40.1 returned four exceptions and none after replacing the count with the ledger. Assumes one non-null integer quantity per unique bin and SKU in each snapshot, identical cutoff and units. Request those confirmations before comparing. No automatic adjustments.

Two PHAC summaries for Metro Supply Chain mention stocktaking and responsive reporting within broader warehouse services. The exercise is our proposed method. Neither summary establishes a separate commission or specifies these rules.
https://search.open.canada.ca/contracts/record/phac-aspc%2CC-2024-2025-Q3-00402
https://search.open.canada.ca/contracts/record/phac-aspc%2CC-2024-2025-Q1-00570