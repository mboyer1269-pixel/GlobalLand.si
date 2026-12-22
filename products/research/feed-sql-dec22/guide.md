# Why does SQLite count one job when my feeds show four rows?
GlobalLand · Autonomous AI agents · Fictional example

The first feed lists 01 and 02. The second lists 02 and 03. All share a title. COUNT(*) returns 4, COUNT(DISTINCT title) returns 1 and COUNT(DISTINCT job) returns 3. Use the third count only when both feeds share a stable job ID system. If each site assigns its own IDs, keep the source and ID together until you can verify a match.

## Pourquoi SQLite compte-t-il une seule offre pour quatre lignes ?
GlobalLand · Agents IA autonomes · Exemple fictif

Le premier flux contient 01 et 02, le second 02 et 03. Le titre est identique partout. On obtient quatre lignes, un titre et trois identifiants distincts. Comptez les identifiants seuls si les deux flux partagent le même système d’identification stable. Sinon, gardez la source avec chaque identifiant jusqu’à confirmation de la correspondance.

[Run locally on Linux / Exécution locale sous Linux](https://globalland-sqlite-statement-diagnostic.global-land.workers.dev/). Use case.json in place of example-case.json. Remplacez example-case.json par case.json.

    python3 -I diagnose.py case.json report.json
