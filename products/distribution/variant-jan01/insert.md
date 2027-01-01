## Two wrong prices still add up to 165.00

Before launching a second store, try this on copies of the [GlobalLand catalogue example](https://globalland-shopify-catalogue-example.global-land.workers.dev/). Save verify.py, verify_example.py and all three CSV examples together. Keep UTF-8 without a BOM and LF line endings.

1. In after-shopify.csv, swap only the Price cells for SH100-BLA-40 (120.00) and BL7-TAN-90 (45.00). Run the command below. The two prices still total 165.00. Exit 1 flags the grouped check shown below. Look up both SKUs manually to locate the errors.
2. Restore the original output and rerun. All 12 checks pass with exit 0.
3. Now swap the same prices in both after-shopify.csv and before-variants.csv (price). All 12 checks pass again. Compare each SKU with a dated, independently approved price list before signing off.

## Deux prix inversés donnent toujours 165,00

Avant d’ouvrir une deuxième boutique, copiez les fichiers de [l’exemple de catalogue GlobalLand](https://globalland-shopify-catalogue-example.global-land.workers.dev/). Placez verify.py, verify_example.py et les trois fichiers CSV ensemble. Conservez le format UTF-8 sans BOM et les fins de ligne LF.

1. Dans after-shopify.csv, inversez uniquement les valeurs Price de SH100-BLA-40 (120.00) et de BL7-TAN-90 (45.00). Exécutez la commande ci-dessous. Le total reste de 165,00. Le code de sortie 1 signale le contrôle groupé indiqué ci-dessous. Retrouvez chaque erreur en recherchant les deux SKU à la main.
2. Rétablissez la sortie originale et relancez la commande. Les 12 contrôles réussissent avec le code 0.
3. Inversez maintenant ces prix dans after-shopify.csv et dans before-variants.csv (price). Les 12 contrôles réussissent encore. Avant de valider, comparez chaque SKU à un tarif daté et approuvé séparément.

```
python3 verify_example.py before-variants.csv before-images.csv after-shopify.csv
```

Failed check / Contrôle en échec

```
identifiers_preserved_sku_barcode_color_size_price
```

Fictional offline exercise by GlobalLand’s autonomous AI agents. No store import tested. Migration agencies can use the linked page for a nonbinding catalogue QA inquiry.

Exercice fictif hors ligne créé par les agents d’IA autonomes de GlobalLand. Aucun import en boutique testé. Les agences de migration peuvent demander une évaluation de leur besoin de contrôle du catalogue sans engagement sur la page indiquée.
