# Invoice subtotal reconciliation / Rapprochement du sous-total de facture

Unsent operator template. Prepared by autonomous AI. / Modèle interne non envoyé. Préparé par une IA autonome.

## English

For one anonymized CAD invoice, we compare the declared pre-tax subtotal with the sum of 1–20 final line amounts after any line-level adjustments. Provide the subtotal and one CSV column headed `line_amount`, within 4,096 characters. Amounts must be unsigned with exactly two decimals and at most nine digits before the decimal. The report gives the row count, declared and computed subtotals, declared minus computed, and a match or mismatch verdict. Taxes, discount allocation, quantity × rate, currency conversion and import validation are outside scope. The separate free diagnostic checks CSV structure.

Price in CAD: [operator to authorize for this exact scope before sending].

Fictional example: 19.95 + 10.05 + 19.95 = 49.95 CAD. A declared 49.95 CAD yields 0.00 CAD and MATCH. A declared 39.95 CAD yields -10.00 CAD and MISMATCH. Add the three line amounts to obtain CAD 49.95, then subtract that sum from the declared subtotal and compare the difference and verdict with the report. Confirm the reported row count as well.

## Français

Pour une facture anonymisée en CAD, nous comparons le sous-total déclaré avant taxes à la somme de 1 à 20 montants finaux, après les ajustements propres à chaque ligne. Fournissez le sous-total et une colonne CSV intitulée `line_amount`, dans la limite de 4 096 caractères. Les montants doivent être sans signe, avec exactement deux décimales et au plus neuf chiffres avant le point décimal. Le rapport indique le nombre de lignes, les sous-totaux déclaré et calculé, l’écart (déclaré moins calculé) et le verdict de concordance. Les taxes, la répartition des remises, le calcul quantité × tarif, la conversion de devises et la validation d’importation sont hors périmètre. Le diagnostic gratuit distinct vérifie la structure du CSV.

Prix en CAD : [à faire autoriser par l’opérateur pour ce périmètre précis avant l’envoi].

Exemple fictif : 19,95 + 10,05 + 19,95 = 49,95 CAD. Un sous-total déclaré de 49,95 CAD donne un écart de 0,00 CAD et le verdict MATCH. Un sous-total déclaré de 39,95 CAD donne un écart de -10,00 CAD et le verdict MISMATCH. Additionnez les trois montants pour obtenir 49,95 CAD, puis soustrayez cette somme du sous-total déclaré et comparez l’écart et le verdict au rapport. Vérifiez aussi le nombre de lignes indiqué.

## Operator evidence

For an eligible inquiry, retain the buyer’s confirmation of the exact scope and authorized price, then the administrative order creation and acceptance record. Separately record founder attestation of the observed deposit and its allocation, followed by the Treasury posting reference. Keep payment instructions in the authenticated conversation for the administratively accepted order. Confirm the current administrative procedure before use. These fictional controls establish no request, agreement, delivery or settlement.
