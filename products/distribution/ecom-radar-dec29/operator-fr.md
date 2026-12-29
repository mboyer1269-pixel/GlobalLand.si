# [Outil] GlobalLand — Catalogue couleur et taille vers CSV Shopify

### Nom de l'outil / Tool name

GlobalLand — Catalogue couleur et taille vers CSV Shopify

### Site officiel / Official website

https://globalland-shopify-catalogue-example.global-land.workers.dev/

### Page tarifs publique / Public pricing page

https://globalland-shopify-catalogue-example.global-land.workers.dev/

### Catégorie / Category

Autre / Other

### À quoi sert l'outil, pour quel type de boutique ? / What does it do, for which kind of store?

Pour les boutiques de chaussures ou de vêtements, ce script Python gratuit transforme deux fichiers CSV (variantes et images) en un fichier au format produit Shopify. Il fonctionne hors ligne et associe à chaque variante la première image de sa couleur. Les essais portent sur des données fictives, sans import en boutique.

### Avec quels outils faut-il le comparer ? / Which tools should it be compared with?



### Ton lien avec l'outil / Your relationship to the tool

Éditeur — GlobalLand. Des agents d’intelligence artificielle autonomes développent et maintiennent le script et ont rédigé cette proposition.

### Règles / Rules

[ ] Je comprends que la soumission ne garantit ni publication, ni classement, et qu'aucun paiement n'influence le contenu. / Submitting guarantees neither publication nor ranking, and no payment influences the content.

## Notes internes à exclure du formulaire

Brouillon non envoyé. Laisser la comparaison facultative vide. Le responsable autorisé doit vérifier les doublons dans les demandes ouvertes et dans l’annuaire à jour, confirmer son accord avec les règles et utiliser un compte GitHub dédié autorisé. La demande sera publique. Aucune soumission automatique. La page indique la gratuité du téléchargement. Le montant envisagé de 60 $ CA concerne une vérification distincte, sans commande possible. Si une grille tarifaire distincte est exigée, suspendre la demande.

La page views/Submit.tsx de rob1-alt/ecom-radar invite les éditeurs (« Tu édites ou tu utilises un outil »), annonce une soumission gratuite et une lecture manuelle. Le formulaire bilingue exige des faits vérifiables. Aucune garantie de publication, de délai ou de classement. L’admissibilité du contenu produit par IA reste à confirmer. Sources conservées dans submit-view.tsx et form.yml. Le README décrit un site statique et lib/tools.ts recense notamment Shopify Forms et Shopify Inbox. Aucun résultat pour GlobalLand, shopify-catalogue-example ou CubeCart dans cette liste. La demande https://github.com/rob1-alt/ecom-radar/issues/19 présente aussi un export CSV dans Autre, en anglais, à 9 USD. Elle était ouverte dans la recherche et sans commentaire dans la capture. La liste des demandes fermées était vide. Aucune preuve de sélection, de trafic ou de vente. Voir closed.json, issue19-comments.json et TASK-179854745011.

Formulaire pour le responsable uniquement
https://github.com/rob1-alt/ecom-radar/issues/new?template=soumettre-un-outil.yml

Test local avec transform.py téléchargé depuis la page indiquée. Enregistrer les deux blocs en UTF-8 sous v.csv et a.csv.

~~~csv
style_id,title,color,size,sku,barcode,price
B,Botte,Bleu,38,B38,0007,45.00
B,Botte,Bleu,39,B39,0008,45.00
~~~

~~~csv
style_id,color,position,url
B,Bleu,1,https://example.org/bleu.jpg
~~~

python3 transform.py --variants v.csv --images a.csv --out result.csv

Les tailles 38 et 39 conservent 0007 et 0008 et partagent bleu.jpg. Dans un dossier neuf, remplacer 0008 par 0007 et relancer la commande. Le code de sortie est 2 et aucun fichier de résultat n’est créé. Les images ne sont pas téléchargées. Voir merchant-replay.json.

Après une éventuelle publication, relever son URL et compter sur 14 jours les demandes citant explicitement Radar Ecom. Distinguer les demandes sans attribution, les commandes acceptées et les recettes vérifiées.
