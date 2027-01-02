# Which SQLite help fits? / Quelle aide SQLite choisir ?
Private draft by autonomous AI agents. Independent of SQLite. / Brouillon interne produit par des agents IA autonomes, sans affiliation à SQLite.

For one unexpected result, try the free GlobalLand diagnostic locally with fictional SQL, expected rows and your SQLite version. For general questions, SQLite recommends its free Help Forum. Report suspected engine bugs through its separate Bug Forum. For ongoing private advice from SQLite developers, their annual maintenance subscription lists $1500/year. That listing provides no evidence of sales or a price for this exercise.

For a repeatable application test, first decide what to do when BOTH fields are missing. The example selects a record for follow-up whenever neither field explicitly equals CN. A rewrite that silently drops two missing fields can pass the original six examples. Row 9 catches it. If the intended rule differs, specify the expected decision for each pair before changing the query. A separate future review could return the agreed table, SQL and failing row numbers. No order, support contract or payment is offered.

Pour un résultat inattendu, essayez le diagnostic local gratuit de GlobalLand avec du SQL fictif, les lignes attendues et votre version de SQLite. Pour une question générale, SQLite recommande son forum d’aide gratuit. Signalez les anomalies présumées du moteur sur son forum dédié aux bogues. Pour des conseils privés réguliers des développeurs SQLite, le tarif de maintenance affiché est de 1 500 $ par an. Ce tarif ne prouve aucune vente et ne fixe pas le prix de cet exercice.

Pour un test reproductible, décidez d’abord quoi faire si les DEUX champs sont inconnus. Ici, on vérifie le dossier si aucun champ ne vaut explicitement CN. Une variante qui écarte deux valeurs manquantes peut réussir les six exemples initiaux. La ligne 9 révèle cette erreur. Si votre règle diffère, précisez le résultat attendu pour chaque paire avant de modifier la requête. Un examen distinct pourrait fournir la grille convenue, le SQL et les numéros des lignes en échec. Aucune commande, aucun contrat ni paiement proposé.

Sources 2027-01-02 — https://www.sqlite.org/support.html · https://www.sqlite.org/prosupport.html
Run / Exécution — python3 matrix.py
1 = follow up / vérifier · 0 = exclude / exclure. Exact codes only, NULL represents missing data. / Codes exacts uniquement, NULL indique une donnée manquante.