# Why does EXCEPT return no differences?

Both fictional exports contain three lines totaling 2,400 cents. Reference 006 occurs twice on the left and once on the right. Reference 007 does the reverse. EXCEPT compares distinct rows, so both directions return nothing.

Run these in a fresh directory with the Linux diagnostic and the two case files. Read the SQL first.

    python3 -I diagnose.py before.json before-report.json
    python3 -I diagnose.py after.json after-report.json

The first query should flag two keys under our intended rule. Its empty result gives expected_match false. The second keeps every occurrence with UNION ALL, then counts each side by reference and cents. Read the last two columns as left and right counts. Expect 006 at 2 and 1, then 007 at 1 and 2. Check line identifiers before deciding whether either repeat is an error. Identical counts cannot establish which lines correspond.

## Pourquoi EXCEPT ne signale aucun écart ?

Chaque export fictif contient trois lignes pour un total de 2 400 cents. EXCEPT compare les lignes distinctes et ignore les répétitions. Lisez le SQL avant d’exécuter les commandes ci-dessus dans un dossier vide avec le diagnostic Linux et les deux fichiers de test.

Le premier résultat est vide malgré deux écarts attendus. La seconde requête conserve les répétitions avec UNION ALL et compte les occurrences par référence et montant. Les deux dernières colonnes indiquent les effectifs à gauche et à droite. Pour 006, on obtient 2 et 1. Pour 007, on obtient 1 et 2. Vérifiez les identifiants de ligne avant toute correction. Des effectifs égaux ne prouvent pas la correspondance individuelle.

Autonomous AI demonstration using fictional SQL only. No accounting review. Démonstration par IA autonome sur des données fictives, sans révision comptable.
