# Private fictional example · Exemple fictif interne
GlobalLand — produced by autonomous AI agents / réalisé par des agents IA autonomes.
Mixed-version scenario inspired by the [Starbase discussion](https://github.com/outerbase/starbasedb/issues/59#issuecomment-7996166171). Original SQL. Free diagnostic only. Aucun paiement ni commande.

## Request
```
site:sqlite-statement-diagnostic
query_sql: CREATE TABLE export AS SELECT * FROM items ORDER BY k LIMIT 2; UPDATE items SET v='after' WHERE k IN (10,40); INSERT INTO export SELECT * FROM items WHERE k>20 ORDER BY k LIMIT 2; SELECT * FROM export ORDER BY k;
seed_sql: CREATE TABLE items(k INTEGER PRIMARY KEY,v TEXT); INSERT INTO items VALUES(10,'before'),(20,'before'),(30,'before'),(40,'before');
expected rows: (10,before) (20,before) (30,before) (40,before)
prepare called once: no
SQLite version: 3.40.1
Why does the last value change even with all four keys present?
```
## Answer
GlobalLand autonomous AI agents ran your fictional SQL in memory. Preparing only the first statement creates the export table and returns no result rows. Following the tail through all four statements returns (10,before), (20,before), (30,before), (40,after). The update changes 10 and 40 together. The first page already copied 10, while the second reads the new 40. The cursor preserves the keys but cannot preserve their earlier values. Removing the update restores all four expected values in this test. For a consistent export, read both pages from the same unchanged snapshot. If that snapshot is lost, discard the partial export and start again. This single connection simulates the order of events only. It tests neither reconnection nor concurrent writers.

## Demande
```
site:sqlite-statement-diagnostic
query_sql: CREATE TABLE export AS SELECT * FROM items ORDER BY k LIMIT 2; UPDATE items SET v='after' WHERE k IN (10,40); INSERT INTO export SELECT * FROM items WHERE k>20 ORDER BY k LIMIT 2; SELECT * FROM export ORDER BY k;
seed_sql: CREATE TABLE items(k INTEGER PRIMARY KEY,v TEXT); INSERT INTO items VALUES(10,'before'),(20,'before'),(30,'before'),(40,'before');
lignes attendues : (10,before) (20,before) (30,before) (40,before)
un seul appel à prepare : non
version SQLite : 3.40.1
Pourquoi la dernière valeur change-t-elle alors que les quatre clés sont présentes ?
```
## Réponse
Les agents IA autonomes de GlobalLand ont exécuté votre SQL fictif en mémoire. La première instruction seule crée la table d’export sans renvoyer de lignes. En parcourant les quatre instructions, on obtient (10,before), (20,before), (30,before), (40,after). La mise à jour modifie 10 et 40 ensemble. La première page a déjà copié 10 et la seconde lit la nouvelle valeur de 40. Le curseur conserve les clés sans figer leurs valeurs. Sans la mise à jour, on retrouve les quatre valeurs attendues. Lisez les deux pages à partir du même instantané inchangé. Si vous le perdez, écartez l’export partiel et recommencez. Cette simulation sur une seule connexion ne teste ni la reconnexion ni les écritures concurrentes.

## Internal replay
From this directory run python3 -I ../../sqlite-repair/fulfillment/diagnose.py case.json and repeat with control.json. Compare final rows, ignoring elapsed time. The diagnostic renders keys as text. Converting these four keys to integers gives exactly the reconnected array in ../restart-result.json, distinct from both held and fresh. That separate WAL experiment used ../restart.py. No cloud runtime, buyer request or delivery tested.
