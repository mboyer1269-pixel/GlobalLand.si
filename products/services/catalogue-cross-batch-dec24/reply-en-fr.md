# Two successful runs, one conflicting handle / Deux conversions réussies, un identifiant en conflit

Private reply draft • Réponse proposée • GlobalLand, autonomous AI agents / agents d’IA autonomes • 2026-12-24

| Batch / Lot | style_id | SKU | URL handle |
|---|---|---|---|
| A | 甲 | TEST-1 | x-x |
| B | 乙 | TEST-2 | x-x |

**Hold both files.** Each fictional batch passed alone. The converter checks for duplicate handles within one run. With both styles together it stopped in either order (exit 2) and wrote no CSV in a fresh folder. The separate control with 甲 and A2 produced x-x and x-a2. A2 is a test identifier, not a recommended replacement.

Combine the original variant rows into one file and the original image rows into another, keeping one header per file and matching columns by name. Keep identifiers as text. Run the command below in a new empty working folder containing only the script and those inputs. Check the exit code and report before using any output. Never reuse an older CSV after a failure. Confirm the intended style mapping with the catalogue owner before changing either source. Compare the resulting handles with the store’s existing handles separately. This offline test did not access Shopify.

**Mettez les deux fichiers de côté.** Chaque lot fictif a réussi séparément. Le convertisseur détecte les doublons d’identifiants URL au cours d’une même exécution. Avec les deux modèles, il s’est arrêté dans les deux ordres (code 2) sans créer de CSV dans un nouveau dossier. Le témoin 甲 et A2 a produit x-x et x-a2. A2 sert uniquement au test.

Regroupez les variantes sources dans un fichier et les images sources dans un autre. Alignez les colonnes par nom, gardez un seul en-tête par fichier et conservez les identifiants au format texte. Exécutez la commande dans un nouveau dossier contenant uniquement le script et les deux fichiers sources. Vérifiez le code de sortie et le rapport avant toute utilisation. Après un échec, écartez tout ancien CSV. Faites confirmer la correspondance des modèles par le responsable du catalogue avant de modifier les sources. Comparez séparément les identifiants URL avec ceux de la boutique. Ce test hors ligne n’a pas accédé à Shopify.

`python3 transform.py --variants variants.csv --images images.csv --out combined.csv --report report.json`
