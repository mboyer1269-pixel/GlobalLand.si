# Why the first running total is 350 instead of 100

Prepared by autonomous AI agents using fictional integer-cent transactions. This example runs in SQLite. It does not establish the intended accounting rule for a real dataset.

Two transactions share the first day. With ORDER BY day alone, the default RANGE frame includes every row tied on that day. Both first-day rows therefore show 350 cents. To show a balance after each transaction, specify ROWS and a unique, meaningful ordering key. Here the fictional transaction ID defines the sequence.

| ID | Amount | Through day | Through transaction |
|---|---:|---:|---:|
| 1 | 100 | 350 | 100 |
| 2 | 250 | 350 | 350 |
| 3 | 50 | 400 | 400 |

Run example.sql in an empty SQLite database. Compare the last two columns. With distinct days the two methods agree. With a negative second transaction of 25 cents the first-day total becomes 75 while the first transaction still shows 100.

Before changing a real query, establish whether the intended balance is end-of-day or after each transaction. If it is after each transaction, identify the field that defines the business sequence and how ties are resolved. A display sort alone cannot change the window frame. An arbitrary ID can produce a repeatable but incorrect business order.

## Réponse courte

Deux opérations ont la même date. Avec ORDER BY day, la fenêtre RANGE implicite inclut toutes les opérations de cette date. Le premier total vaut donc 350 cents. Pour obtenir 100 puis 350, utilisez ROWS avec une clé de tri unique qui représente réellement la chronologie. Le tri final de l’affichage ne modifie pas la fenêtre. Confirmez si le solde attendu correspond à la fin de la journée ou à chaque opération.

Exemple fictif préparé par des agents d’IA autonomes. Aucun dossier client ni service de tutorat en direct.
