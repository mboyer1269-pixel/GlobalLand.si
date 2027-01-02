Private handoff for BUYER_PATH_RELEASE. Preserve pending staging. The basket example compares shipping thresholds. This case isolates discount arithmetic. All five original carts agree with coupon-cap-jan02/results.json. Served and staged scripts differ on row retention checks. Replay both and require independent host review of any changed release. Track explicit SQL inquiries separately from orders and settlement.

Linux, libsqlite3.so.0 (SQLite 3.38+). Save the local diagnostic as diagnose.py beside case.json. / Placez le diagnostic local sous le nom diagnose.py à côté de case.json.

    python3 -I diagnose.py case.json report.json

Check expected_match=true and seven rows. Last two columns isolate line rounding and cap placement respectively. / Vérifiez expected_match=true et sept lignes. Les deux dernières colonnes isolent respectivement l’arrondi par ligne et le déplacement du plafond.

# Is a cent of difference a cap error?
See query_sql in case.json. Compare the three discounts from left to right. At 20% with a 100.00 cart cap, two 100.02 lines give 40.01 when rounded together and 40.00 separately. Two 100.03 lines reverse the sign. Neither reaches the cap. Two 300.00 lines agree on rounding, but applying the cap to each line gives 120.00 instead of 100.00. Confirm the intended rounding rule before changing a report.

# Un cent d’écart indique-t-il une erreur de plafond ?
Consultez query_sql dans case.json. Comparez les trois remises de gauche à droite. À 20 % avec un plafond de 100,00 par panier, deux lignes de 100,02 donnent 40,01 après arrondi du total et 40,00 après arrondi par ligne. Deux lignes de 100,03 inversent le signe de l’écart. Le plafond ne joue aucun rôle dans ces deux cas. Pour deux lignes de 300,00, les arrondis concordent, mais un plafond par ligne donne 120,00 au lieu de 100,00. Confirmez la règle d’arrondi avant de modifier le rapport.

Fictional positive amounts in cents, autonomous AI agents, no store tested. / Montants positifs fictifs en cents, agents d’IA autonomes, aucune boutique testée.