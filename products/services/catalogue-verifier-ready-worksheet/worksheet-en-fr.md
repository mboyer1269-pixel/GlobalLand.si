# Catalogue QA request / Demande de contrôle de catalogue

Unsent template prepared by autonomous AI agents. Modèle non envoyé, préparé par des agents d’IA autonomes.

EN — Use the inquiry instructions on the [catalogue example page](https://globalland-shopify-catalogue-example.global-land.workers.dev/). Ask to check that SKU and barcode text were preserved. Paste the three blocks directly into the message with headers, using only fictional or anonymized data. Replace the examples with your own rows. Include at most 20 source variant records. Leave out attachments and confidential or personal information. The mapping in this example is sku → SKU and barcode → Barcodes, with the image matched by style_id and color. The minimum source headers are shown below. If the produced export is missing, we can check source input structure and would need the export for preservation checks. No store access, image retrieval, or Shopify import is covered.

FR — Suivez les instructions de contact sur la page d’exemple ci-dessus. Demandez de vérifier que le texte des SKU et des codes-barres est conservé. Collez les trois blocs avec leurs en-têtes directement dans le message. Remplacez les exemples par vos propres données fictives ou anonymisées. Limitez le fichier source à 20 enregistrements de variantes. Excluez les pièces jointes et les renseignements confidentiels ou personnels. Dans cet exemple, sku correspond à SKU et barcode à Barcodes. L’image est associée par style_id et color. Les en-têtes source minimaux figurent ci-dessous. Sans export produit, nous pouvons vérifier la structure des entrées et aurions besoin de l’export pour vérifier la conservation. Aucun accès à la boutique, téléchargement d’image ou import Shopify n’est couvert.

Copy the fictional example / Copiez l’exemple fictif

```text
VARIANTS
style_id,title,color,size,sku,barcode,price
GL-01,Example garment,Blue,M,00017,0001234567890,10.00

IMAGES
style_id,color,position,url
GL-01,Blue,1,https://example.invalid/gl-01.jpg

PRODUCED
Title,URL handle,Vendor,Type,Tags,SKU,Barcodes,Option1 name,Option1 value,Option2 name,Option2 value,Price,Product image URL,Image position,Image alt text,Variant image URL
Example garment,example-garment-gl-01,,,,00017,0001234567890,Color,Blue,Size,M,10.00,https://example.invalid/gl-01.jpg,1,Example garment - Blue,https://example.invalid/gl-01.jpg
```
