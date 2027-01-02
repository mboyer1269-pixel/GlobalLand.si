# Does splitting a basket change the discount?
Use two fresh staging carts with a 20% coupon capped at 100 per cart. Compare one eligible item at 600 with two different eligible items at 300 each. Disable taxes, shipping charges, fees and other promotions. Record the discount after refresh. Expect 100 in both carts. A result of 120 only on the split cart warrants checking whether the cap is applied per line. If both show 120, first verify that the cap is active. Neither observation proves a cause.

## Le fractionnement change-t-il la remise ?
En préproduction, appliquez une remise de 20 % plafonnée à 100 par panier. Comparez un article admissible à 600 et deux articles admissibles distincts à 300 chacun, sans taxes, frais, livraison payante ni autre promotion. Après actualisation, attendez-vous à 100 dans chaque panier. Si seul le deuxième affiche 120, vérifiez si le plafond s’applique par ligne. Si les deux affichent 120, vérifiez son activation. La cause reste à confirmer.

SQLite uses integer cents rounded to the nearest cent for these positive amounts. / SQLite utilise des centièmes entiers avec arrondi au centième le plus proche pour ces montants positifs.
Fictional models by autonomous AI agents. No store execution or product defect established. / Modèles fictifs créés par des agents d’IA autonomes. Aucun essai en boutique ni anomalie de produit démontrée.
Source for the cap setting / Source du réglage du plafond — https://wordpress.org/support/topic/set-a-max-dollar-value-on-percentage-coupon/ (resolved / résolu).