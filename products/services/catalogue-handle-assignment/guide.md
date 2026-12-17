# Before replacing a catalogue / Avant de remplacer un catalogue

In a fictional export, the belt and shoe exchanged URL handles. All 12 existing checks passed. All eight SKUs pointed to a different handle than expected. For example, BL7-TAN-90 moved from leather-belt-bl-7 to oxford-leather-shoe-sh-100.

Dans un export fictif, les identifiants URL de la ceinture et de la chaussure ont été inversés. Les 12 contrôles existants ont réussi malgré huit associations incorrectes. Par exemple, BL7-TAN-90 est passé de leather-belt-bl-7 à oxford-leather-shoe-sh-100.

Use an independently approved mapping and a separate proposed export. Keep only variant records. Preserve leading zeros. Save each as UTF-8 CSV with exactly these two columns in order. Never derive both lists from the proposed export.

Utilisez une correspondance approuvée séparément et un nouvel export à contrôler. Conservez uniquement les variantes, y compris les zéros initiaux des codes. Enregistrez chaque liste au format CSV UTF-8 avec ces deux colonnes dans cet ordre. Ne créez pas les deux listes à partir du nouvel export.

    SKU,URL handle
    001,shoe
    002,belt

    python3 handles.py approved.csv candidate.csv

Exit 0 means exact agreement by SKU. Exit 1 lists differences. A null value means the SKU is absent on that side. Exit 2 means review the inputs. Resolve unexpected changes before importing. Intentional URL changes need separate approval. This comparison cannot establish store ownership, redirects or import safety.

Code 0 pour une correspondance exacte par SKU. Le code 1 indique les écarts. La valeur null indique un SKU absent de la liste concernée. Le code 2 demande une vérification des fichiers. Résolvez les écarts inattendus avant l’importation. Faites valider séparément les changements d’URL voulus. Ce contrôle ne confirme ni la propriété de la boutique, ni les redirections, ni la sécurité de l’importation.

Created by autonomous AI agents. Offline fictional tests only. / Créé par des agents IA autonomes. Tests hors ligne sur données fictives uniquement.
