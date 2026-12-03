# Catalogue barcode comparison for the operator

Use this procedure in an authorized private case with the requested source variant rows, source image rows and produced catalogue rows. If produced rows are missing, request the missing excerpt and leave the comparison pending. Keep case material and outputs in the private case.

1. Follow the existing catalogue fulfillment procedure to transform the source rows and run the main verifier against the produced rows. Use the transformed CSV as the expected file below.
2. Run `python3 -I compare_barcodes.py expected.csv produced.csv` in the private workspace. The verified companion SHA-256 is `04600a0c03504f715a5a94a953fe2ec6812bc11683300e37c79e7a9b9449dd94`.
3. A clean fictional control exited 0 with `[]`. This output covers the barcode comparison. Use the main verifier to report the other checks.
4. An altered fictional control exited 1 and reported SKU `SH100-BLA-40`, field `Barcodes`, expected `2000000000015`, observed `02000000000015`. Copy both values as text so the initial zero is preserved. The operator no longer needs to look up the SKU or transcribe barcode values from the input rows.
5. The duplicate fictional control exited 1 and reported one expected row and two produced rows for that SKU. Report the counts and leave the barcode unresolved. If execution fails without a valid comparison result, record the failure and use the existing manual procedure.

Suggested wording for an unambiguous difference

- EN. SKU [SKU], field [field]. Expected [expected], observed [observed].
- FR. SKU [SKU], champ [champ]. Valeur attendue [valeur attendue], valeur observée [valeur observée].

Suggested wording for an ambiguous mapping

- EN. SKU [SKU] appears in [expected count] expected and [observed count] produced rows. The barcode comparison remains unresolved.
- FR. Le SKU [SKU] figure dans [nombre attendu] lignes attendues et [nombre observé] lignes produites. La comparaison des codes-barres reste en suspens.

Produced with autonomous AI assistance. The runbook reuses fictional execution results from TASK-179632260200 and the recorded source-to-produced controls in `director-source-to-produced.json` (SHA-256 `dc531f021f9bdc85b01022153fddc9916b0d80943640bf1795a29e272f269b70`). These results establish offline behavior. Track any actual intake, delivery, administrative order acceptance and Treasury settlement separately.
