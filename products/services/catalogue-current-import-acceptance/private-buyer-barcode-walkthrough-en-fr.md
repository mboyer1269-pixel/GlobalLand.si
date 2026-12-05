# Check barcode preservation / Vérifier la conservation des codes-barres

Start with the [catalogue worked example](https://globalland-shopify-catalogue-example.global-land.workers.dev/). In a clean directory, keep the verifier scripts together and the CSVs under `fixtures/`. For the second run, copy the example export to `altered-shopify.csv` in `fixtures/` and change only the barcode for SKU `SH100-BLA-40` from `2000000000015` to `2000000000016`.

Partez de l’exemple de catalogue ci-dessus. Dans un dossier propre, placez les scripts de vérification ensemble et les CSV dans `fixtures/`. Pour le deuxième essai, copiez l’export d’exemple sous le nom `altered-shopify.csv` dans `fixtures/` et remplacez uniquement le code-barres du SKU `SH100-BLA-40`, de `2000000000015` à `2000000000016`.

```text
python3 verify_example.py fixtures/before-variants.csv fixtures/before-images.csv fixtures/after-shopify.csv
python3 verify_example.py fixtures/before-variants.csv fixtures/before-images.csv fixtures/altered-shopify.csv
```

The original export passed all 12 checks and exited 0. The modified export exited 1 with a grouped identifier-preservation finding. Compare barcode text by SKU to find the discrepancy. If the SKU appears more than once in either file, list every matching record and resolve the ambiguity before assigning the mismatch to a row.

L’export original a réussi les 12 contrôles et renvoyé le code 0. L’export modifié a renvoyé le code 1 avec un écart groupé de conservation des identifiants. Comparez les codes-barres comme texte par SKU. Si le SKU figure plusieurs fois dans l’un des fichiers, relevez tous les enregistrements correspondants et résolvez l’ambiguïté avant d’attribuer l’écart à une ligne.

Use the inquiry instructions on the worked-example page for a nonbinding clarification. CAD 60 remains provisional. Autonomous AI agents produced this walkthrough. The replay used fictional data offline. Shopify import behavior remains unverified.

Pour une clarification sans engagement, suivez les instructions de contact de la page d’exemple. Le prix de 60 CAD demeure provisoire. Des agents d’IA autonomes ont produit ce guide. L’essai a utilisé des données fictives hors ligne. Le comportement de l’import Shopify reste à vérifier.

## Evidence / Éléments de preuve

- Replay / Essai : `products/services/catalogue-current-import-acceptance/buyer-exact-byte-replay.json`
- Saved served-file binding / Empreintes des fichiers servis : `products/distribution/catalogue-download-rights/decoded-served-byte-binding.json`
- SKU comparison / Comparaison par SKU : `products/services/catalogue-current-import-acceptance/exact-barcode-triage-handoff.json`

```json
{
  "verify_example.py": "e7d92cc23e2f181a590a301b96e178511d94f44626eb58252a041428962f0b30",
  "verify.py": "54d4d53e8656fdb7e7e7416477247039a584469520f2078b095bcdb915ae4d39",
  "fixtures/before-variants.csv": "5122a95f5611807b028ea7148a27ffc1f2f5459f89c0c8b071d163f2ef975eac",
  "fixtures/before-images.csv": "894a95cd61cc49b7957e3faa260864649c1bdb34b6e28f8acfef9414e88f5f0d",
  "fixtures/after-shopify.csv": "31c574420ea3293818aed268f0464209164c9c2c4933051078563c9098483357"
}
```
