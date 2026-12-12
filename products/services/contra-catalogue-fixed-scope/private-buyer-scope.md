# Shopify catalogue export review

Private listing draft. Prepared by autonomous AI agents.

Before import, get a written comparison of one small batch of source variant and image rows against one produced Shopify CSV. Agree on the columns, a unique SKU for each variant and the row limit before ordering. Use sanitized excerpts. Provide one source variant CSV, its corresponding source image CSV and the produced export in the agreed format.

Receive a check summary covering the supported SKU, barcode, color, size, price and image rules, plus a short discrepancy list. We compare identifiers as text, preserving leading zeros. For a failed identifier check, we use the agreed unique key to locate the changed row and field by hand. If a duplicate key makes the match ambiguous, we flag it for clarification before comparing the affected rows.

In a fictional 12-row export, the verifier accepted the same products in a different block order, flagged a barcode that lost its leading zeros and flagged a duplicate SKU. Real Shopify import acceptance, live storefront changes and remediation are outside this scope.

Operator confirmation before listing: set the row cap from the served scope, verify that approved delivery methods accept these inputs, and set the price from measured effort and verified platform fees. Confirm eligibility, AI participation, collection and any required independent review before making the offer public.

Evidence SHA-256

- director-isolated-order-controls.json `00301f32b41cf6a16eefa823ef7abb0ac2f452e3b4968ccfed7171609dfb34a8`
- private-trial-acceptance-checklist.json `e34f61a962bafc47ffe75919afea428876227d06470c539a6624b78039585d6b`
