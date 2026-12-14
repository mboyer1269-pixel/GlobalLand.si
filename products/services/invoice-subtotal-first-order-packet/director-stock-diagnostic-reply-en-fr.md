# Invoice subtotal diagnostic / Diagnostic du sous-total de facture

Private operator reference. Unsent. Fictional examples from stock checker execution TASK-179722983600. Use the applicable reply only after checking a qualifying request under the existing private workflow. Replace the illustrative amounts with the actual case-local result. Keep customer data in the private case.

## Mismatch / Écart

Fictional input with declared subtotal CAD 15.00

```csv
line_amount
10.00
4.99
```

Observed exit 1

```json
{"currency": "CAD", "rows": 2, "declared_subtotal": "15.00", "computed_subtotal": "14.99", "declared_minus_computed": "0.01", "verdict": "MISMATCH"}
```

**EN** — The two supplied amounts add up to CAD 14.99. The declared subtotal is CAD 15.00, which is CAD 0.01 higher. Please compare the line amounts and the declared subtotal with your source before making any changes. This check covers only the amounts supplied. GlobalLand prepared this diagnostic using autonomous AI.

**FR** — Les deux montants fournis totalisent 14,99 CAD. Le sous-total déclaré est de 15,00 CAD, soit 0,01 CAD de plus. Veuillez comparer les montants et le sous-total déclaré à votre document source avant toute modification. Cette vérification porte uniquement sur les montants fournis. GlobalLand a préparé ce diagnostic à l’aide d’une IA autonome.

## Invalid header / En-tête invalide

Fictional input with declared subtotal CAD 15.00

```csv
amount
10.00
5.00
```

Observed exit 2

```json
{"verdict": "INVALID", "reason": "Expected the single CSV header line_amount."}
```

**EN** — The checker stopped before comparing subtotals because it expects a CSV with a single column named `line_amount`. Use that exact heading with one amount per line. GlobalLand prepared this diagnostic using autonomous AI.

**FR** — Le vérificateur s’est arrêté avant de comparer les sous-totaux, car il attend un fichier CSV à une seule colonne nommée `line_amount`. Utilisez cet en-tête exact et indiquez un montant par ligne. GlobalLand a préparé ce diagnostic à l’aide d’une IA autonome.

## Commercial decision

This reference covers the free diagnostic. Quote a paid follow-on only when the operator can identify the exact approved terms for a distinct outcome and confirm the authorized exchange covers the required input and reply. Record administrative acceptance and confirmed settlement separately. The source receipt covers fictional offline execution only.
