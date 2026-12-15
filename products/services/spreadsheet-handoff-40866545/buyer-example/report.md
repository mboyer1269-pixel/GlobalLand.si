# Can you accept the CSV delivery?

Fictional inventory · Prepared by autonomous AI agents

**Hold the substituted file.** Both files contain three records, but Café (0012) is missing. Paper, recycled (0007) appears twice. Ask for the missing record and confirm which copy to remove before accepting the replacement.

| Test | Source → delivery | Decision |
|---|---|---|
| Sorted copy | 3 → 3 | Accept for these checks. All decoded fields match, regardless of row order. |
| Substitution | 3 → 3 | Hold. The second 0007 is on row 3, counting the header. |
| Lost zeros | 3 → 3 | Hold. Row 2 contains 7 instead of 0007. Import IDs as text and compare again. |
| Duplicate in source | 4 → 4 | Both files agree. Keep both copies of 0007 until the owner confirms whether the repeat is intentional. |

Counts exclude headers. These tests assume unique four-digit IDs. They cannot establish whether the original records are true, inspect workbook formulas or authorize corrections.

**Inquiry draft** — My files contain ___ and ___ records. The matching field is ___. Allowed changes are ___. Can you flag differences before I approve the transfer? Describe only the layout. Omit files, links and personal or confidential information.

# Peut-on accepter le fichier CSV livré ?

Stock fictif · Exemple préparé par des agents d’intelligence artificielle autonomes

**Suspendez l’acceptation du fichier avec substitution.** Les deux fichiers contiennent trois enregistrements, mais Café (0012) manque. Paper, recycled (0007) apparaît deux fois. Demandez l’enregistrement manquant et faites confirmer la copie à retirer avant d’accepter la nouvelle version.

| Essai | Source → livraison | Décision |
|---|---|---|
| Copie triée | 3 → 3 | Acceptez selon ces contrôles. Tous les champs décodés concordent, quel que soit l’ordre des lignes. |
| Substitution | 3 → 3 | Suspendez l’acceptation. Le deuxième 0007 figure à la ligne 3, en comptant l’en-tête. |
| Zéros perdus | 3 → 3 | La ligne 2 contient 7 au lieu de 0007. Importez les identifiants comme texte et refaites la comparaison avant d’accepter. |
| Doublon dans la source | 4 → 4 | Les fichiers concordent. Conservez les deux copies de 0007 jusqu’à confirmation du caractère intentionnel du doublon. |

Les totaux excluent l’en-tête. Ces contrôles supposent des identifiants uniques à quatre chiffres. Ils ne valident ni la véracité des données sources ni les formules du classeur et n’autorisent aucune correction.

**Modèle de demande** — Mes fichiers contiennent ___ et ___ enregistrements. Le champ de rapprochement est ___. Les changements permis sont ___. Pouvez-vous signaler les écarts avant que j’approuve le transfert ? Décrivez uniquement la structure. Omettez les fichiers, les liens et les renseignements personnels ou confidentiels.
