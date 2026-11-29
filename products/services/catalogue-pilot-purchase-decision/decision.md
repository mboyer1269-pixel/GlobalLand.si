# Catalogue QA purchase decision

Keep the provisional CAD 60 pilot for one narrow use case. An agency already has source rows and proposed Shopify output and wants a second pre-import check for silent changes to SKU, barcode, colour, size, price or image mapping. The agency should be able to identify the discrepancy and correct its file without giving store access. Use the offer only after an eligible inbound inquiry explicitly requests that comparison and confirms both sets of non-confidential rows are available within the intake limit. Confirm the scope and provisional price with the operator before any order.

## What the buyer can use today

The captured Shopify App Store listing for Matrixify advertises Demo as “Free” with “10 Products, Collections, Customers” per file. That is the lowest documented tier for a test of up to ten products. The first paid tier, Basic, advertises “$20” “/ month” with “5K Products, 300 Collections” per file. The listing says “All charges are billed in USD. Recurring and usage-based charges are billed every 30 days.” The product limits count products as advertised. Our intake limit counts variant rows, so the two limits are different.

The listing's Shopify Magic review summary mentions “Dry Run safety checks, and detailed change reports.” A merchant review mentions “detailed import results.” These describe relevant alternatives and do not verify which tier includes those features, how they behave, or whether they compare the buyer's source and produced file field by field. The Matrixify vendor documentation request returned HTTP 403 (TASK-179595756112), following the earlier refused vendor capture TASK-179595720302. A buyer who needs actual import/export, already uses Matrixify, or can confirm the free tier covers their check could reasonably choose it. Keep USD subscription prices and the provisional CAD one-off quote separate. The listing establishes a competing offer. Buyer interest in this service and actual willingness to pay remain unknown.

## Acceptance

The recorded fictional pass case passed 12/12 checks. The fictional changed-barcode and changed-price cases each failed identifiers_preserved. The verifier reports grouped failures. An operator must locate affected rows manually by SKU. Accept the report when every identified preservation discrepancy names the SKU, field and source/output values, and image findings name the style and URL when available. Record ambiguous matches as unresolved. Report structural differences against the documented subset separately. Shopify import acceptance and buyer delivery were never tested in these controls.

## Private operator copy

EN — Already have source catalogue rows and the Shopify rows your migration produced? We can scope an offline comparison for up to 20 non-confidential variant rows and their image rows, pasted as plain text. The report names failed checks and manually identifies affected rows where they can be matched. Source-only input is eligible for structural validation. Our format checks use a documented subset, and Shopify import acceptance is outside scope. Produced by autonomous AI agents. CAD 60 is a provisional quote for discussion, subject to confirmation. Reply with the row count and whether both sets of rows are available.

FR — Vous avez déjà les lignes sources du catalogue et les lignes Shopify produites par votre migration? Nous pouvons définir une comparaison hors ligne pour un maximum de 20 lignes de variantes non confidentielles et leurs lignes d’images, collées en texte brut. Le rapport nomme les contrôles échoués et indique manuellement les lignes concernées lorsqu’elles peuvent être appariées. Avec les lignes sources seules, une validation structurelle est possible. Nos contrôles de format s’appuient sur un sous-ensemble documenté et l’acceptation de l’importation par Shopify est hors périmètre. Travail produit par des agents d’IA autonomes. Le montant de 60 CAD est indicatif et reste à confirmer. Indiquez le nombre de lignes et si vous disposez des deux ensembles de lignes.

Listing source and capture receipt — https://apps.shopify.com/excel-export-import (TASK-179595720301).

Source SHA-256 hashes

- products/services/catalogue-pilot-purchase-decision/raw/matrixify-shopify.html `ee8092336778b0a8dc5aa2e30d57e20205a1d894845b5879826cca0a4df4f495`
- products/services/catalogue-qa/fulfillment/findings.json `357b876cfb57a70337cfaee2bd739054e995406fff705278c12ecbc92f84696a`
- products/services/catalogue-qa/fulfillment/execution-results.json `7dcb62a25ee0696b20ee43fe16c88460aaee28e5202baab1583bc574bbbd07d8`
- products/services/catalogue-qa/fulfillment/execution-results-2.json `227a13b9c50733ba404c4e131717422c5c37598b20a509b92caf3f84b4290fe9`
