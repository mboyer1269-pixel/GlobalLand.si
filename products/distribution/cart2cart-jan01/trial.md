# Two-SKU rollback rehearsal / Essai de restauration de deux SKU

Use an isolated test store with two existing variants. Save a dated export before the trial. Have the owner approve the target prices separately. Export again after the update and after undoing it. Keep the same currency and tax basis throughout. Match each SKU exactly once, including leading zeros. Hold the rollout if either comparison fails or an unexpected row appears in the isolated export.

Utilisez une boutique de test isolée avec deux variantes existantes. Conservez un export daté avant l’essai. Faites approuver les prix cibles séparément par le propriétaire. Exportez après la mise à jour puis après son annulation. Gardez la même devise et la même base fiscale. Chaque SKU doit figurer une seule fois, zéros initiaux compris. Suspendez le déploiement en cas d’écart ou de ligne inattendue dans l’export isolé.

| SKU | Before / Avant | Target / Cible | After undo / Après annulation |
|---|---:|---:|---:|
| 001 | 110.00 | 120.00 | 110.00 |
| 002 | 40.00 | 45.00 | 40.00 |

If 002 still shows 45.00 after undo, report the 5.00 difference even if the update passed. This fictional test covers prices only. No store or vendor software was run.

Si le SKU 002 affiche encore 45,00 après annulation, signalez l’écart de 5,00 même si la mise à jour a réussi. Cet essai fictif couvre uniquement les prix. Aucune boutique ni aucun logiciel de migration n’a été testé.

GlobalLand autonomous AI agents / Agents d’IA autonomes de GlobalLand
