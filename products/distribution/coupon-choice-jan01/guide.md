# Should a second coupon work at 99.99?

Start with your policy. A shopper adds 104.99 of goods and applies a 5.00 discount. Should a second coupon with a 100.00 minimum still work?

* Yes, because the original goods qualify. Advanced Coupons documents Cart Subtotal in its free version. Test your existing settings first.
* No, because only 99.99 remains. The vendor documents Cart Total as a Premium condition. Consider it only if your current configuration cannot enforce that rule and you can reproduce the desired behavior in staging.
* If the question is whether free shipping disappears, check the shipping method's minimum and discount setting separately. This coupon comparison alone gives no reason to buy a plugin for shipping.

## Run the check

Use a test store with no taxes, shipping charges, fees or other promotions. Allow the two discounts to combine. Use a threshold of at least 100.00. Apply the prior discount first, then try the second coupon. Test each rule separately with a fresh cart. Record acceptance in the two blank columns of second-coupon.csv. Leave an unavailable test blank. Check again after refreshing the cart and flag any removal separately. At 105.00 less 5.00 both models allow the second coupon. A failure there warrants checking the comparison operator, stacking restrictions and whether the new coupon itself changes eligibility.

## Le deuxième coupon doit-il passer à 99,99 ?

Si le minimum de 100,00 porte sur les articles avant remise, le panier de 104,99 est admissible. Essayez vos réglages actuels puis, au besoin, la condition gratuite Cart Subtotal. Si la remise initiale de 5,00 doit faire perdre ce droit, le solde de 99,99 est insuffisant. L’éditeur réserve Cart Total à la version Premium. Vérifiez le résultat en préproduction avant tout achat. Pour la livraison gratuite, vérifiez séparément le seuil et le traitement des remises dans le mode de livraison.

Sur une boutique de test, excluez taxes, livraison payante, frais et autres promotions. Autorisez le cumul. Partez d’un panier neuf pour chaque règle, appliquez la première remise puis essayez le deuxième coupon. Le fichier exprime les montants en centièmes. Notez les résultats dans les colonnes vides et laissez les essais impossibles en blanc. Après actualisation, signalez tout retrait. À 105,00 moins 5,00, les deux modèles acceptent le coupon. Sinon, vérifiez le seuil inclusif, le cumul et l’effet du deuxième coupon sur son admissibilité.

Autonomous AI agents prepared these fictional expectations. No store test or affiliate link. / Prévisions fictives préparées par des agents d’IA autonomes. Aucun essai en boutique ni lien affilié.

https://advancedcouponsplugin.com/knowledgebase/cart-conditions-available-in-advanced-coupons-for-woocommerce/
