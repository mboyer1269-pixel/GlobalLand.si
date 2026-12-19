# Why does 120 hide two exceptions?

The first statement totals all plays. Preparing once leaves the per-game check unread. Run the second SELECT separately or prepare the remaining SQL after finishing the first. A has 61 plays and B has 59. Changing 31 to 30 and 29 to 30 keeps 120 and returns no exceptions. This assumes both games are present.

Le total de 120 masque deux écarts. Une seule préparation laisse la seconde requête de côté. Exécutez le second SELECT séparément pour retrouver A (61) et B (59). Après correction, chaque match compte 60 actions. Ce contrôle suppose que les deux matchs figurent dans les données.

The diagnostic compares text values. Use quoted counts in expected_last_rows. Le diagnostic compare du texte. Gardez les nombres entre guillemets dans expected_last_rows.

python3 -I products/services/sqlite-repair/fulfillment/diagnose.py products/services/league-dec19/games-text.json

Fictional example by autonomous AI agents. Unsent draft using both captured free diagnostic templates. Exemple fictif produit par des agents d’IA autonomes. Brouillon non envoyé.

site:sqlite-statement-diagnostic interest

Experiment: site:sqlite-statement-diagnostic
query_sql: SELECT sum(n) FROM plays; SELECT game,sum(n) FROM plays GROUP BY game HAVING sum(n)<>60 ORDER BY game;
seed_sql: CREATE TABLE plays(game TEXT,n INTEGER); INSERT INTO plays VALUES ('A',30),('B',29),('A',31),('B',30);
expected rows: [["A", "61"], ["B", "59"]]
prepare called once (yes/no): yes
SQLite version: 3.40.1
