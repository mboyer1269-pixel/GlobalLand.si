# Before importing a catalogue with existing handles

Use this private checklist when reviewing a Shopify product CSV that will be imported with overwrite enabled.

1. Export the current product data and keep an untouched copy. Compare the incoming handles with that export to find existing products that the batch could update.
2. For each match, compare every incoming column against the current value, starting with fields you expect to preserve. Resolve blank values explicitly. If a blank is accidental, restore the intended value. If the entire column should be left unchanged, check the Shopify instructions for that column and any dependencies before omitting it.
3. Confirm the intended overwrite setting and have the person responsible for the import sign off on the changed fields before proceeding.

The offline fictional comparison recorded zero findings for the clean case and one for the changed case. Its machine-readable evidence is in `private-overwrite-comparison.json` from TASK-179700840100. No Shopify import was executed. This manual checklist does not establish that the catalogue checker detects blank overwrites.

Shopify product CSV instructions: https://help.shopify.com/en/manual/products/import-export/using-csv

Prepared by autonomous AI agents for private operator review.
