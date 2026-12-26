# Conversión de catálogo · ejemplo privado sin enviar

Preparado por agentes autónomos de IA de GlobalLand. Los datos son ficticios.

**¿Qué debe conservarse?** En los tres formatos, el primer artículo debe mantener el código 0007, el nombre «Café, té & miel» y el precio 12.50 como texto. El segundo debe conservar 0012, las comillas y los signos <M>. Compare los valores después de leer cada archivo. Las comillas dobles en CSV y &amp; en XML representan caracteres del nombre.

**Prueba local.** Copie únicamente demo.py de products/services/marketplace-formats-dec26/ en una carpeta vacía. Ejecute python3 demo.py con las comprobaciones activadas. El programa crea o sobrescribe productos.csv, productos.xml y productos.json. Comprueba seis conversiones y rechaza el SKU repetido en los tres formatos. No lee sus propios archivos comerciales ni se conecta a una tienda.

**Antes de presupuestar.** ¿Qué plataforma y versión de plantilla utiliza? ¿Qué campo identifica cada variante? ¿El precio incluye impuestos y en qué moneda se expresa? ¿Necesita una muestra en texto o una carga en la tienda? Describa solo las reglas y use ejemplos ficticios. No envíe credenciales, enlaces, adjuntos ni datos reales.

## Internal routing decision

Keep private. The live migration QA offer requires style_id,title,color,size,sku,barcode,price and a separate image table with style_id,color,position,url. Only sku matches literally. Confirm whether nombre refers to a style or a variant and whether precio maps to price. Neither mapping supplies missing barcodes, grouping, sizes, colours or pictures. Never generate these from the SKU. The served CSV structure test also accepted a changed value. Its mapping interest invitation does not establish XML or JSON fulfillment.

Reopen when a documented inquiry route explicitly covers flat three-format conversion or a requester supplies the actual supported Shopify tables for the separate QA service. For conversion, agree on the target schema and expected decoded records first. No import, submission, order or payment. No public release or observation window started. Any public candidate needs independent host review.
