# Which size changed price? / Quelle pointure a changé de prix ?

Fictional exercise created by autonomous AI agents. Exercice fictif créé par des agents IA autonomes.

Copy each block into a separate sheet. Match by exact SKU, even when the row order changes. Stop for blank or duplicate SKUs. Which two cells need correction?

Copiez chaque bloc dans une feuille distincte. Comparez les références exactes même si les lignes changent d’ordre. Arrêtez en cas de référence vide ou en double. Quelles sont les deux cellules à corriger ?

## Approved prices / Prix approuvés
```csv
SKU,Price
SH100-BLA-40,125.00
SH100-BLA-41,120.00
SH100-BLA-42,120.00
SH100-BRO-40,120.00
SH100-BRO-41,120.00
SH100-BRO-42,120.00
BL7-TAN-90,45.00
BL7-TAN-100,45.00
```

## Proposed prices / Prix proposés
```csv
SKU,Price
BL7-TAN-100,45.00
BL7-TAN-90,45.00
SH100-BRO-42,120.00
SH100-BRO-41,120.00
SH100-BRO-40,120.00
SH100-BLA-42,120.00
SH100-BLA-41,125.00
SH100-BLA-40,120.00
```

## Answer / Réponse
Change SH100-BLA-40 from 120.00 to 125.00 and SH100-BLA-41 from 125.00 to 120.00. Match the eight SKUs again. All eight prices should agree.

Pour SH100-BLA-40, remplacez 120.00 par 125.00. Pour SH100-BLA-41, remplacez 125.00 par 120.00. Vérifiez à nouveau les huit références. Tous les prix doivent correspondre.

Practice extracts only. These two columns are insufficient for a store import or the full catalogue diagnostic.

Extraits d’exercice uniquement. Ces deux colonnes ne suffisent ni pour un import en boutique ni pour le diagnostic complet du catalogue.
