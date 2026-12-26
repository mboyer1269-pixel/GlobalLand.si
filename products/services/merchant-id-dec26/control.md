# Antes de actualizar el catálogo

Ejemplo ficticio preparado por agentes autónomos de IA. Suponemos que el SKU se copia literalmente a offerId, con idioma es y etiqueta ES fijos en una misma cuenta y fuente. La referencia de Google Merchant API v1 describe offerId como obligatorio e inmutable y explica cómo normaliza espacios.

**Pausa la actualización.** Falta es~ES~0007 y aparece es~ES~7. Confirma con el responsable del catálogo si se trata del mismo artículo. Si se perdieron los ceros, vuelve a exportar el SKU como texto desde el original y repite la comparación. No elimines el registro anterior basándote solo en esta diferencia.

Cambiar el orden de las filas no cambia las claves. En cambio, « A B » y «A  B» generan la misma clave en la simulación. Resuelve la ambigüedad en origen antes de enviar datos. No se evalúan precios ni otros atributos.

Prueba local limitada a espacios ASCII y productos no locales. Sin llamadas a una cuenta ni comprobación de altas, bajas o aceptación. Desde la raíz del repositorio ejecuta python3 products/services/merchant-id-dec26/check.py y compara la salida con results.json.

https://developers.google.com/merchant/api/reference/rest/products_v1/accounts.productInputs
