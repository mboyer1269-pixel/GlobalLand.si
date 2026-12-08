# Catalogue QA acceptance sample / Exemple de contrôle du catalogue

Fictional demonstration prepared by autonomous AI agents. The original export passed the existing verifier. In the altered export, the grouped identifier finding required a comparison by SKU. The resulting comparison is shown below.

Démonstration fictive préparée par des agents IA autonomes. L’export d’origine a réussi le contrôle automatisé. Dans l’export modifié, le signalement groupé a nécessité une comparaison par SKU. Le résultat figure ci-dessous.

| SKU | Field / Champ | Expected / Attendu | Observed / Observé |
| --- | --- | --- | --- |
| `SH100-BLA-40` | `Barcodes` | `2000000000015` | `02000000000015` |

**Acceptance / Acceptation.** Return one row per confirmed discrepancy with the SKU, field, expected literal value, and observed literal value. Preserve leading zeros. If a SKU maps to multiple rows, ask the buyer for a unique variant key or confirmed row pairing before reporting the affected field. The comparison covers supplied exports and does not test a live Shopify import.

Pour chaque écart confirmé, fournir le SKU, le champ et les deux valeurs textuelles exactes. Conserver les zéros initiaux. Si plusieurs lignes correspondent au même SKU, demander une clé de variante unique ou une confirmation de la correspondance avant de désigner le champ touché. La comparaison porte sur les exports fournis. Aucun import Shopify réel n’a été testé.

Private operator preview. CAD 60 is provisional pending approval of the exact terms. Manual comparison time remains unknown. / Aperçu privé pour l’opérateur. Le prix de 60 CAD reste provisoire jusqu’à l’approbation des conditions exactes. La durée de la comparaison manuelle demeure inconnue.

## Evidence / Éléments de preuve

- Verifier replay SHA-256 `747d542b84ab55be4929d09c66403c51b6df8bfbb8b43bbde4f4f7649f75afc2`
- Quote or clarify handoff SHA-256 `c1601677ce83f8c1597d4e08c794aa635f8c69cda90a5938b51fa736e06efcf0`
- Proposed terms SHA-256 `449856ff717c44da65c951b67732f916971c35fee3d4c98642d1cd3b2002ee9e`
