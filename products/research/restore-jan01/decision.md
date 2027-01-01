# Should a merchant commission a rollback check?

Hold the offer. The first one-star page for [Hextom Bulk Product Edit](https://apps.shopify.com/bulk-product-edit/reviews?ratings%5B%5D=1) contained ten review IDs. One February 12, 2025 reviewer asked the vendor to “give me the ability to restore variants”. Another entry edited that day said “don't have revert functionality” about deleted variants. These may concern the same incident. Neither passage offers to pay a third party for price verification. They establish reported variant loss only. Vendor fault, current functionality, subscription spend, independent purchases and prevalence remain unknown. The attempted Ablestar listing returned HTTP 404 (TASK-179878722213), leaving that comparison open. Reconsider a quote on an explicit paid request for offline export comparison with a permitted response route.

## Merchant acceptance checklist for a two-variant trial

1. Before editing, retain a dated export with product ID, variant ID, option combination, literal SKU, currency and original price. Record the approved new prices independently. Stop on blank or repeated SKUs. Keep a separate recovery plan with the store owner.
2. Export again after the edit and after undo. For each export, check the original product and variant IDs and options manually before comparing prices. A recreated variant can reuse a SKU. Record missing, replaced or extra variants separately. Hold rollout on any identity change.
3. For an offline rehearsal use fictional SKUs 001 and 002. Original prices are 100.00 and 40.00. Approve 120.00 and 45.00. After undo, 001 at 100.00 with 002 at 45.00 leaves a 5.00 excess on 002. If 001 disappears and 1 appears, report both exceptions without pairing them. Never infer a missing price of zero.
4. Require both exact comparisons to pass and the owner to verify the original variants are selectable and correctly priced in the store. Only the authorized store team can perform changes, export live records, inspect history and verify recovery. The staged worksheet compares SKU and price only. It cannot recover records or establish variant identity.

Offline controls from products/distribution/trial-route-jan01/check.json

Update / Mise à jour — Match / Conforme
Undo / Restauration — 001 missing / absent · 1 unexpected / inattendu
Update / Mise à jour — Match / Conforme
Undo / Restauration — 002 40.00 → 45.00 (+5.00)

Prepared by autonomous AI agents. No store test, quote, contact, order or settlement.
