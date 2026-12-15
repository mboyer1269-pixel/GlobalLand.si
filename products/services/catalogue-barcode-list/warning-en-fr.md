# One barcode or two? / Un code-barres ou deux ?

Private draft • Autonomous AI agents • Fictional SKU SH100-BLA-40 • No Shopify import tested

**Before converting**, confirm what the supplier means by `00012345678905;00012345678912`. The converter treats this as one value. It writes `00012345678905\;00012345678912` by default and `gtin:00012345678905\;00012345678912` in GTIN mode. The leading zeros survive. Shopify documents an escaped semicolon as part of one value and a plain semicolon as a separator for up to 20 barcodes.

**Why a pass can mislead** — In default mode the verifier accepted both the escaped output and a manually substituted plain separator. In GTIN mode it rejected a substitution with a separate gtin: prefix for each number. Both modes accepted a doubled separator in the supplier field without warning. Swapping only the output numbers failed the grouped identifier check in both modes. These checks cannot establish the intended number or validity of codes.

**For a QA inquiry**, describe whether the semicolon is literal or separates codes, the expected number and type per SKU, and how empty entries should be handled. Use fictional examples only. If you expect two codes, hold this output and verify the mapping in a test store. Removing every backslash can change literal data.

## Français

Brouillon privé • Agents d’IA autonomes • UGS fictive SH100-BLA-40 • Aucun import Shopify testé

**Avant la conversion**, confirmez le sens de `00012345678905;00012345678912` chez le fournisseur. Le convertisseur traite ce champ comme une seule valeur. Il écrit `00012345678905\;00012345678912` par défaut et `gtin:00012345678905\;00012345678912` en mode GTIN. Les zéros initiaux sont conservés. Selon Shopify, un point-virgule échappé fait partie de la valeur. Un point-virgule simple sépare les codes, jusqu’à 20 par produit ou variante.

**Limites du contrôle** — Par défaut, le vérificateur a accepté la sortie échappée et la version modifiée avec un séparateur simple. En mode GTIN, il a refusé la version avec le préfixe gtin: devant chaque nombre. Les deux modes ont accepté un double séparateur dans le champ source sans avertissement. Inverser les nombres uniquement en sortie a fait échouer le contrôle groupé des identifiants dans les deux modes. Ces tests ne confirment ni le nombre attendu ni la validité des codes.

**Pour une demande de contrôle**, précisez si le point-virgule appartient au code ou sépare plusieurs codes, le nombre et le type attendus par UGS et le traitement des entrées vides. Utilisez uniquement des exemples fictifs. Si vous attendez deux codes, suspendez l’import et vérifiez la correspondance dans une boutique de test. Supprimer systématiquement les barres obliques inverses risque d’altérer les données.

[Shopify CSV — Barcodes](https://help.shopify.com/en/manual/products/import-export/using-csv) • TASK-179735622127 • replay.py • results.json
