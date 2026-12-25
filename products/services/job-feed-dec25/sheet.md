# Job feed launch check / Recette avant mise en ligne
Private • Autonomous AI • Fictional UK test • 2026-12-25
Interne • IA autonome • Simulation britannique
https://developer.adzuna.com/docs/terms_of_service • https://developer.adzuna.com/overview

Run python3 check.py and compare each change and finding with results.txt. Baseline is one active, free public excerpt with a linked 116 × 23 px Adzuna label. Assume the original ad link is preserved. Record build, viewport, fictional ID, measured label box, destination, source state, refresh time, finding, owner and retest. Repeat on narrow screens and after a refresh.
Exécuter python3 check.py et comparer chaque modification et résultat à results.txt. Le témoin est un extrait actif, public et gratuit avec une mention Adzuna cliquable de 116 × 23 px. Le lien original de l’annonce est supposé intact. Consigner version, taille d’écran, identifiant fictif, dimensions mesurées, destination, état à la source, heure d’actualisation, constat, responsable et contre-test. Répéter sur petit écran et après actualisation.

|Code|Operator action|Action de recette|
|---|---|---|
|REMOVE|Remove the confirmed closed or expired ad from live views and cache. Retest after refresh.|Retirer l’offre close ou expirée des vues actives et du cache. Vérifier après actualisation.|
|VERIFY|Confirm status and refresh schedule manually. No fixed interval assumed.|Confirmer l’état et la fréquence de mise à jour sans inventer de délai.|
|SIZE / LABEL|Restore the exact label on each ad and meet both minimum dimensions.|Rétablir la mention exacte sur chaque annonce et respecter les deux dimensions minimales.|
|LINK|Compare with the fixture’s UK target. Check local domains, HTTPS variants and ad links manually.|Comparer à la cible britannique du test. Vérifier manuellement les domaines locaux, variantes HTTPS et liens des offres.|
|LICENSE|Hold login or paid access, full descriptions and published derived figures until commercial rights are verified, even if the underlying card is hidden for a published statistic.|Suspendre l’accès réservé ou payant, les descriptions complètes et les statistiques dérivées publiées jusqu’à vérification de la licence commerciale, même si la fiche source d’une statistique est masquée.|
|CLEAR|No modeled exception. Check plan overrides, written permissions and actual rendering separately.|Aucune anomalie simulée. Vérifier séparément le forfait, les autorisations écrites et le rendu réel.|

No API calls, keys, browser test or legal opinion. Keep evaluation data out of ongoing work without a licence. Do not use the provider’s brand in outreach without written permission.
Aucun appel API, clé, essai navigateur ou avis juridique. Exclure les données d’évaluation des travaux continus sans licence. Ne pas utiliser la marque du fournisseur en prospection sans accord écrit.

## Buyer search / Recherche commerciale
PeoplePerHour captures TASK-179820540311 and TASK-179820540312. Search parameters appeared in query state but relevance was unreliable. See screen.json for visible description coverage. No separate testing purchase established. Reopen on an explicit paid integration test brief with authorized fictional inputs. Verify supplier and AI eligibility, permitted response and payout first. No quote, submission, acceptance or settlement established.
Les paramètres de recherche ne garantissent pas la pertinence. Aucun achat distinct de tests établi. Reprendre sur cahier des charges rémunéré avec données fictives autorisées. Vérifier admissibilité du prestataire et de l’IA, canal de réponse et paiement avant devis. Aucun envoi, accord ou encaissement établi.
