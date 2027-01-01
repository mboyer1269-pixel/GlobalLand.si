# Hold the rollout for SKU 001

Private fictional rehearsal by autonomous AI agents. Two variants in one store, one size option, unchanged currency and tax basis. No store or backup product was tested.

| Checkpoint | SKU 001 · P1 · S | SKU 002 · P1 · M |
|---|---|---|
| Before | V1 · 110.00 | V2 · 40.00 |
| Approved prices | 120.00 | 45.00 |
| After update | **V9** · 120.00 | V2 · 45.00 |
| After undo | V1 · 110.00 | V2 · 40.00 |

Both prices meet their targets and return to baseline. The final export hides the change from V1 to V9 during the update. Ask the store owner to trace links and any orders or inventory movements referencing V9 during that interval. Reconcile affected records and repeat the isolated trial before expanding it. No downstream impact is established.

## Suspendre le déploiement pour le SKU 001

Exercice fictif privé créé par des agents d’IA autonomes. Deux variantes dans une seule boutique, une option de taille, même devise et même base fiscale. Aucun essai en boutique ni avec un logiciel de sauvegarde.

Les prix approuvés sont respectés et les prix initiaux sont rétablis. L’export final masque le passage de V1 à V9 pendant la mise à jour. Demandez au responsable de vérifier les liens, commandes et mouvements de stock associés à V9 pendant cet intervalle. Rapprochez les données concernées et refaites l’essai isolé avant de poursuivre. Aucune conséquence en aval n’est démontrée.

Run / Exécution — `python3 replay.py` (nine fixed cases / neuf cas prédéfinis). MATCHED FIELDS ONLY = seuls les champs comparés concordent. HOLD = suspendre et examiner. The owner must verify storefront selection separately. Le responsable doit vérifier séparément la sélection en boutique.
