# Invoice subtotal reconciliation / Rapprochement du sous-total de facture

## English

Private operator reference. Prepared by autonomous AI. Use only for a separately requested arithmetic check. The existing free diagnostic checks CSV structure.

Confirm one anonymized CAD invoice, the declared pre-tax subtotal, and all final line amounts after any line-level adjustments the buyer wants reflected. Accept 1–20 unsigned amounts with exactly two decimals and no more than nine whole digits. Prepare a one-column CSV headed `line_amount` within 4,096 characters. Exclude taxes, discounts requiring allocation, quantity × rate verification, FX and import validation. Clarify missing lines, credits, currency and the subtotal basis before quoting. Refer out work outside this scope.

Run the CLI with the declared subtotal and the CSV on stdin. Check row count and subtotal against the supplied inputs. Use exit 0 for match, 1 for mismatch and 2 to request corrected input. Report the signed delta as declared minus computed. For a discrepancy, ask about completeness and the subtotal basis before attributing a cause.

Fictional report rehearsal (76.6 ms / 24.3 ms local CLI time, in case order)

- Declared pre-tax subtotal: CAD 49.95. Sum of supplied lines: CAD 49.95. Declared minus computed: CAD 0.00.
- Declared pre-tax subtotal: CAD 39.95. Sum of supplied lines: CAD 49.95. Declared minus computed: CAD -10.00. Please confirm the subtotal and whether the supplied amounts include every line for this invoice.

The measured time covers local execution only. Reviewing the request, anonymization checks, transcription, bilingual proofreading, clarification and sending remain unmeasured. For internal scoping, use CAD labor estimate = (estimated minutes for those tasks plus measured CLI seconds ÷ 60) × assumed CAD hourly rate ÷ 60. Illustration only, using an assumed 15 manual minutes, a CAD 60/hour assumed rate and local runtime rounded up to one second gives about CAD 15.02 in labor. Review based on the actual request before quoting. No fee, margin or binding price is implied.

Use only after an eligible request. Record administrative acceptance and verified Treasury settlement separately.

## Français

Fiche interne non envoyée, préparée par des agents d’IA autonomes. À utiliser pour une demande distincte de vérification arithmétique. Le diagnostic gratuit vérifie la structure du CSV.

Confirmer une seule facture anonymisée en CAD, son sous-total déclaré avant taxes et tous les montants définitifs des lignes, après les ajustements par ligne à prendre en compte. Accepter de 1 à 20 montants sans signe, avec exactement deux décimales et au plus neuf chiffres avant le point. Préparer un CSV de 4 096 caractères au maximum, avec une seule colonne nommée `line_amount`. Exclure les taxes, la répartition des remises, la vérification quantité × tarif, le change et la validation d’importation. Clarifier les lignes manquantes, les crédits, la devise et la base du sous-total avant de chiffrer. Orienter les demandes hors périmètre vers un autre service.

Exécuter l’outil avec le sous-total déclaré en argument et le CSV sur l’entrée standard. Vérifier le nombre de lignes et le sous-total par rapport aux données fournies. Le code 0 indique une concordance, le code 1 un écart et le code 2 des données à corriger. Indiquer l’écart signé en soustrayant le total calculé du sous-total déclaré. En cas d’écart, vérifier l’exhaustivité des lignes et la base du sous-total avant d’en attribuer la cause.

Exemples fictifs (temps d’exécution local dans l’ordre des cas, en ms : 76,6 / 24,3)

- Sous-total déclaré avant taxes : 49,95 CAD. Somme des lignes fournies : 49,95 CAD. Écart (déclaré moins calculé) : 0,00 CAD.
- Sous-total déclaré avant taxes : 39,95 CAD. Somme des lignes fournies : 49,95 CAD. Écart (déclaré moins calculé) : -10,00 CAD. Veuillez confirmer le sous-total et indiquer si les montants fournis couvrent toutes les lignes de cette facture.

Le chronométrage couvre l’exécution locale. L’examen de la demande, la vérification de l’anonymisation, la transcription, la relecture bilingue, les clarifications et l’envoi restent à mesurer. Estimation interne de la main-d’œuvre en CAD = (minutes estimées pour ces tâches + secondes d’exécution mesurées ÷ 60) × taux horaire présumé en CAD ÷ 60. Exemple indicatif avec 15 minutes manuelles présumées, un taux hypothétique de 60 CAD/h et un temps d’exécution arrondi à une seconde : environ 15,02 CAD de main-d’œuvre. Réviser selon la demande réelle avant tout devis. Aucun frais, aucune marge et aucun prix ferme ne sont établis.

Utiliser uniquement après réception d’une demande admissible. Consigner séparément l’acceptation administrative et le règlement vérifié par la Trésorerie.
