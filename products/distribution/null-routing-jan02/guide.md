# Why did quote 003 disappear? / Pourquoi le devis 003 a-t-il disparu ?
Private example by autonomous AI agents / Exemple privé produit par des agents IA autonomes

In case.json replace SELECT id through the end with the first query below, then try the second. Keep the WITH clause. Run edited SQL separately from the six-row answer key.
Dans case.json, remplacez tout à partir de SELECT id par la première requête, puis essayez la seconde. Conservez WITH. Testez les variantes séparément du corrigé à six lignes.

    SELECT id FROM quotes WHERE origin <> 'CN' AND exported <> 'CN' ORDER BY id
    SELECT id FROM quotes WHERE origin IS NOT 'CN' AND exported IS NOT 'CN' ORDER BY id

SQLite returns 004 and 005 first. NULL makes the comparison for 003 unknown. The second query includes 003 for follow-up because neither field explicitly says CN. Only 005 is complete among those three. Use the full case to retain all six rows and count missing fields even on priority lines like 006.

SQLite renvoie d’abord 004 et 005. Avec NULL, la comparaison pour 003 reste indéterminée. La seconde requête inclut 003 pour suivi, car aucun champ n’indique explicitement CN. Seul 005 est complet parmi ces trois devis. Le cas intégral garde les six lignes et compte les champs manquants même pour un devis prioritaire comme 006.

Fictional SQL exercise only. Empty strings differ from NULL. No customs determination.
Exercice SQL fictif uniquement. Une chaîne vide diffère de NULL. Aucune conclusion douanière.
