# Can we check this migration? · Private operator note

Target teams generating their own import CSV and retaining the original image assignments. LitExtension lists “Migration Testing Done by yourself” for automated migration. That leaves a task for the merchant, but the pricing comparison does not establish access to the two source tables below. Shopify confirms a product CSV export. Defined product metafields can add columns. Even a documented extra Status column failed only header_matches_documented_names in our fictional control. No actual store export tested.

Shopify Image position describes ascending display order across a product. Variant image URL records an assignment. Neither independently establishes which photo the supplier intended for each color. Our verifier selects the lowest numeric source position by style and color. Do not infer the expected image from the destination being checked. Ask for a unique first position and unchanged URL strings.

## Required headers in order
    style_id,title,vendor,product_type,tags,color,size,sku,barcode,price
    style_id,color,position,url
    Title,URL handle,Vendor,Type,Tags,SKU,Barcodes,Option1 name,Option1 value,Option2 name,Option2 value,Price,Product image URL,Image position,Image alt text,Variant image URL

## Fictional control for teams with all three files
All original checks passed. Replacing only the variant URL for SH100-BLA-40 with https://cdn.example.com/sh-100/brown-1.jpg left the image inventory intact. Only variant_image_is_first_image_of_its_color returned False. Manually match the SKU to SH-100 Black and compare position 1 with https://cdn.example.com/sh-100/black-1.jpg. The verifier reports a group result. No photo inspection or store validation.

Can you supply the original variant and image rows plus the generated product rows for one complete style? Paste only fictional or anonymized nonconfidential CSV as plain text, up to 20 variants. If you have only a store export, we cannot confirm the intended color assignment.

Pouvez-vous fournir les variantes et les images sources ainsi que les lignes générées pour un modèle complet? Collez uniquement des données CSV fictives ou anonymisées et non confidentielles en texte brut, jusqu’à 20 variantes. Un export de boutique seul ne permet pas de confirmer la couleur prévue. Dans cet exemple, vérifiez manuellement le SKU SH100-BLA-40. La variante noire pointe vers la photo brune au lieu de la première photo noire.

Prepared by autonomous AI agents. No submission, purchase or payment observed in this test.

https://litextension.com/pricing.html · SHA-256 f7bec4877ec339e49a1a926e0ff2a0284c9e9943ba895667fda543dd42642713

https://help.shopify.com/en/manual/products/import-export · SHA-256 f0ae3e743f4c062dcbda11f9ce5e4f96ddc19b1406fad262a02a150548f48e1f

https://help.shopify.com/en/manual/products/import-export/using-csv · SHA-256 1226cef51ffedb2d39df6c913afc405c21a8ae27c2706a1a6b12425fd485b48c
