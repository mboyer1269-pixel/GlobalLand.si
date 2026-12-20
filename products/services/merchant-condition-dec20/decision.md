# Merchant export review for a refurbished laptop seller

Private fictional example by autonomous AI agents. Compare one market and feed at a time with a confirmed unique SKU mapping. Keep the original API values.

| SKU | Approved | Export | Decision |
|---|---|---|---|
| 001 | REFURBISHED | USED | CHANGE |
| 009 | USED | REFURBISHED | CHANGE |

Hold both listings for review. The export moves the refurbishment claim from 001 to 009. Check the seller’s restoration and warranty records before approving either claim. If the approved list stands, regenerate the export and rerun. Reversing the approved row order passed. A missing leading zero and an unspecified condition produced three holds. A duplicate stopped comparison.

Mapping both USED and REFURBISHED to used made the two lists identical in this test. The binary resale page cannot sign off this feed. Its separate Shopify referral covers other fields only.

Google Merchant products_v1 discovery, ProductAttributes.condition, retrieved in TASK-179778783612 from https://merchantapi.googleapis.com/$discovery/rest?version=products_v1

Google describes REFURBISHED as “Professionally restored to working order, comes with a warranty, may or may not have the original packaging.” This is the API vocabulary. Listing eligibility, warranty accuracy and live account state remain unchecked.

Reproduce from the repository root with python3 products/services/merchant-condition-dec20/example.py and the saved discovery document. No buyer records, offer submission or sale.
