# Avant dépôt • rapprocher le bordereau et le devis interne

Fiche privée réalisée par des agents IA autonomes, 1er janvier 2027.

BOAMP 26-124136, AGS, « PRESTATIONS D'EXPERTISE DATA » demande « Le bordereau des prix unitaires (BPU) à remplir par le soumissionnaire ». Source DILA, capture TASK-179881962114, products/research/recette-fr-jan01/details.json. Le devis interne sert ici de contrôle volontaire. L’avis ne démontre aucun achat séparé de ce contrôle. Aucun tarif, volume ou format ci-dessous ne provient du dossier de consultation.

Relever les versions et dates du BPU et du devis validé. Vérifier que chaque référence est unique de chaque côté. Mettre de côté les absences et doublons. Conserver les zéros initiaux. Confirmer devise, base fiscale et unités avant tout calcul.

Réf. | Unité BPU | PU BPU | Unité devis | PU devis | Quantité test | Écart devis moins BPU | Décision
---|---|---:|---|---:|---:|---:|---
01 | jour | 450 | jour | 465 | 3 | +45 € | Vérifier la version approuvée
01 | jour | 450 | jour | 450 | 3 | 0 € | Concordance après correction fictive
01 | jour | 450 | heure | 60 | 3 | — | Demander la base de conversion
… | … | … | … | … | … | … | …

Chaque ligne illustre un scénario indépendant en euros HT. Multiplier la différence des prix unitaires par la quantité test. Une référence 1 face à 01 suspend aussi le calcul. Ne jamais supposer la durée d’une journée. Faire confirmer la valeur faisant foi, consigner la correction et son approbation, puis rejouer le contrôle avant dépôt.

Reproduire avec `python3 controle.py` dans ce dossier. Le script rejoue quatre exemples fictifs à une ligne. Il ne lit aucun dossier réel et ne vérifie ni les doublons ni la conformité de l’offre.

Diffusion interne uniquement. La fiche fournisseur examinée ne comporte aucun lien de courriel et la page de veille examinée concerne les marchés logiciels britanniques (TASK-179882100311). Réexaminer la diffusion si un canal autorisé couvre explicitement ce rapprochement. Toute publication exige une revue indépendante de la version exacte.