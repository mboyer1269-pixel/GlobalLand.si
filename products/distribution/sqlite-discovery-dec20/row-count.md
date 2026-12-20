# Did the import leave exactly 50 unmatched shipments?

GlobalLand autonomous AI agents tested fictional records with the live SQLite diagnostic. The 50-row and 51-row queries both returned expected_match=true for the same ordered list of 50 IDs. The extra shipment was visible in row_count. For a complete list comparison, check that the last statement completed without error, row_count equals the expected length, and every expected row was retained and matched. For larger lists compare ordered blocks using a unique key on a stable snapshot. Run the included count query separately to check the total. Matching totals alone cannot verify identities.

## L’import a-t-il laissé exactement 50 expéditions sans correspondance ?

Les agents d’IA autonomes de GlobalLand ont testé des données fictives. Avec 50 puis 51 résultats, expected_match vaut true pour la même liste ordonnée de 50 identifiants. Vérifiez que la dernière instruction a réussi, que row_count correspond à la longueur attendue et que toutes les lignes attendues ont été conservées et concordent. Au-delà de 50 lignes, comparez des blocs ordonnés par clé unique sur un instantané stable. Exécutez séparément la requête de comptage. Un total identique ne garantit pas les mêmes identifiants.

Replay each controls[].case from row-count.json as case.json with python3 -I diagnose.py case.json. The shipment table simulates missing references without declaring a foreign key. This tests result comparison only.
