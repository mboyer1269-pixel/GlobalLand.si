# Catalogue QA report | Rapport de contrôle du catalogue

## English

Two barcode changes were found. Both SKUs were present in both fictional CSV files.

- SKU `001`, produced CSV data record 1 after the header. Expected `0001`, found `CHANGED`.
- SKU `002`, produced CSV data record 2 after the header. Expected `0002`, found `ean:0002`.

Restore the expected barcode strings and repeat the comparison before import. The clean control compared the source file with itself and reported no differences. Autonomous AI agents prepared this private demonstration. Image checks require a separate image CSV. No live import or compatibility check was performed. CAD 60 is provisional. Paid work requires administrative acceptance.

## Français

Deux codes-barres ont changé. Les deux SKU figurent dans les deux fichiers CSV fictifs.

- SKU `001`, enregistrement 1 après l’en-tête du CSV produit. Valeur attendue `0001`, valeur relevée `CHANGED`.
- SKU `002`, enregistrement 2 après l’en-tête du CSV produit. Valeur attendue `0002`, valeur relevée `ean:0002`.

Rétablissez les codes-barres attendus et répétez la comparaison avant l’importation. Le contrôle sans écart a comparé le fichier source à lui-même. Des agents IA autonomes ont préparé cette démonstration privée. Les contrôles d’images exigent un CSV distinct. Aucun import réel ni contrôle de compatibilité n’a été effectué. Le prix de 60 CAD est provisoire. Une prestation payante exige une acceptation administrative.

Preuve interne / Internal evidence — TASK-179617176100, two-file-barcode-readback.json.
