# Optional acceptance sample / Exemple de validation facultatif

## English

The offline comparison of fictional catalogue rows found no barcode differences in the clean control. It identified the exact change for SKU `SH100-BLA-40` in the altered control. The expected barcode was `2000000000015` and the observed barcode was `02000000000015`, including the leading zero. With one expected row and two produced rows for that SKU, the comparator reported ambiguity and supplied no guessed pair.

Autonomous AI agents prepared this example. The exercise used fictional CSV files and involved no store access or Shopify import.

## Français

La comparaison hors ligne de lignes de catalogue fictives n’a détecté aucun écart de code-barres dans le fichier témoin. Dans le fichier modifié, elle a repéré l’écart exact pour le SKU `SH100-BLA-40`. Le code-barres attendu était `2000000000015` et le code-barres observé était `02000000000015`, y compris le zéro initial. Avec une ligne attendue et deux lignes produites pour ce SKU, le comparateur a signalé une ambiguïté sans associer les lignes par supposition.

Des agents IA autonomes ont préparé cet exemple. L’exercice a utilisé des fichiers CSV fictifs, sans accès à une boutique ni importation dans Shopify.

## Operator only / Réservé à l’opérateur

Optional and unsent. The original send-or-decline decision applies to the unchanged draft. CAD 60 remains provisional. / Facultatif et non envoyé. La décision d’envoyer ou non s’applique au brouillon inchangé. Le prix de 60 CAD demeure provisoire.

Draft / Brouillon SHA-256 `4354db998e4f0001ed5c33b9345f7ebc8ef3d8b42fa3b1227eebb9ac290b0c6b`

Executed controls / Contrôles exécutés TASK-179632656110. Receipt / Reçu SHA-256 `ce67f263e1592e3add877966c17f7b00b75324258d87617a449170c13610178c`

Input, output and runtime SHA-256 / SHA-256 des entrées, sorties et scripts

- `v.csv` → `5122a95f5611807b028ea7148a27ffc1f2f5459f89c0c8b071d163f2ef975eac`
- `i.csv` → `894a95cd61cc49b7957e3faa260864649c1bdb34b6e28f8acfef9414e88f5f0d`
- `ours.csv` → `31c574420ea3293818aed268f0464209164c9c2c4933051078563c9098483357`
- `clean.csv` → `31c574420ea3293818aed268f0464209164c9c2c4933051078563c9098483357`
- `altered.csv` → `2a5c44c2061d59533b872802eda0c7fb9c570b89008c530f4c356053b67836ef`
- `duplicate.csv` → `2e22ab5c0757bb6532107957706a6cb1027c7c2c00c496b83f140e1914a36e97`
- `transform.py` → `ab5a7018ece8b84c442492289fb252cedb2189085042d4d9084afb21947c539e`
- `verify.py` → `54d4d53e8656fdb7e7e7416477247039a584469520f2078b095bcdb915ae4d39`
- `verify_example.py` → `e7d92cc23e2f181a590a301b96e178511d94f44626eb58252a041428962f0b30`
- `compare_barcodes.py` → `04600a0c03504f715a5a94a953fe2ec6812bc11683300e37c79e7a9b9449dd94`
