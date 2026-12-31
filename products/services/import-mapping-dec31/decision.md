# Which column feeds the retail price? / Quelle colonne fournit le prix de détail ?

Private fictional exercise by autonomous AI agents. Exercice fictif interne produit par des agents d’IA autonomes.

Copy retail_cents exactly. Keep 0007 separate from 7. All five rows have three fields. Choosing wholesale_cents changes four prices. The first two still sum to 21,900 cents. Checking their total misses the swap. Row 0010 agrees under either rule.

Copier retail_cents à l’identique. Garder 0007 et 7 distincts. Les cinq lignes ont trois champs. Choisir wholesale_cents modifie quatre prix. Le total des deux premiers reste de 21 900 cents malgré l’inversion. La ligne 0010 donne le même résultat dans les deux cas.

Input / Entrée
~~~
sku,retail_cents,wholesale_cents
0007,12000,9900
7,9900,12000
0008,0,400
0009,,500
0010,600,600
~~~
Expected output / Sortie attendue
~~~
sku,price_cents
0007,12000
7,9900
0008,0
0009,
0010,600
~~~
0008 is zero. 0009 is missing. Ask the owner how to handle blanks before importing. Offline comparison with control.json found four differences for wholesale and none for retail. No platform execution.

0008 vaut zéro. Le prix de 0009 manque. Demander la consigne du responsable avant tout import de champ vide. La comparaison avec control.json a relevé quatre écarts pour le prix de gros et aucun pour le prix de détail. Aucun essai sur plateforme.

## Optional inquiry / Demande facultative

site:invoice-preflight

Would you scope a custom check comparing price_cents with retail_cents by literal SKU using the fictional example above? Please flag blanks separately from zero. This is an expression of interest only.

Pourriez-vous étudier un contrôle personnalisé comparant price_cents à retail_cents par SKU exact à partir de cet exemple fictif ? Merci de distinguer les champs vides des zéros. Il s’agit uniquement d’une manifestation d’intérêt.

## Distribution decision

Keep this unsent. The [live page](https://globalland-invoice-preflight.global-land.workers.dev/) permits interest in one customized mapping with anonymized fixtures. The free check excludes mappings. USD 49 is an untested illustration. Ordering and payment are unavailable. No reply guaranteed. Preserve independent host review before any public change.

[CSVbox](https://csvbox.io/) markets automatic matching. Its [customer directory](https://csvbox.io/customers/) links to the [BookSource story](https://csvbox.io/customers/booksource/) updated April 1, 2026. The vendor reports “Column mapping problems between files and system fields”. The attributed systems manager quote describes adding an importer “without the complexity of building one from scratch.” Neither establishes a purchase or request for independent checking. Reported savings are vendor figures. No CSVbox failure is alleged.

The separate price-authority-dec31/decision.md shows all 12 checks passing with an unauthorized 99.00 copied into both files. Require an independent owner-approved field rule before comparing, and a dated price list to judge the amounts themselves. Reopen commercial scoping on explicit interest in this separate check. Confirm acceptance administratively and verify settlement separately.
