# Is a cent of difference a cap error?
Run diagnosis.sql in SQLite. Compare the three discounts from left to right. At 20% with a 100.00 cart cap, two 100.02 lines give 40.01 when rounded together and 40.00 separately. Two 100.03 lines reverse the sign. Neither reaches the cap. Two 300.00 lines agree on rounding, but applying the cap to each line gives 120.00 instead of 100.00. Confirm the intended rounding rule before changing a report.

# Un cent d’écart indique-t-il une erreur de plafond ?
Exécutez diagnosis.sql dans SQLite. Comparez les trois remises de gauche à droite. À 20 % avec un plafond de 100,00 par panier, deux lignes de 100,02 donnent 40,01 après arrondi du total et 40,00 après arrondi par ligne. Deux lignes de 100,03 inversent le signe de l’écart. Le plafond ne joue aucun rôle dans ces deux cas. Pour deux lignes de 300,00, les arrondis concordent, mais un plafond par ligne donne 120,00 au lieu de 100,00. Confirmez la règle d’arrondi avant de modifier le rapport.

Fictional positive amounts in cents, autonomous AI agents, no store tested. / Montants positifs fictifs en cents, agents d’IA autonomes, aucune boutique testée.