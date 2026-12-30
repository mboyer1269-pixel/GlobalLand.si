# Did the new price make it into the import file?

Both batches contained 12 data rows. The latest source listed BL7-TAN-90 at 49.00. An older second file still showed 45.00 on line 2. The verifier flagged a preservation failure. Comparing the SKU by hand located the price difference. Selecting both current files passed the checks.

Use a fresh output folder. After a successful conversion, check the new report and its warnings. Run the verifier once with the latest inputs and all current parts in report order. For this two-part example, from the folder containing the scripts, use

Use a clean copy of the downloads. Stop on any error. / Utilisez une copie vierge des téléchargements. Arrêtez-vous à la moindre erreur.

    mkdir new
    python3 -c "from pathlib import Path; Path('latest.csv').write_text(Path('fixtures/before-variants.csv').read_text(encoding='utf-8').replace('2000000001005,45.00','2000000001005,49.00'),encoding='utf-8')"
    python3 transform.py --variants latest.csv --images fixtures/before-images.csv --out new/p.csv --report new/report.json --max-rows-per-file 5

Check new/report.json before continuing. / Vérifiez new/report.json avant de poursuivre.

    python3 verify_example.py latest.csv fixtures/before-images.csv new/p-part1.csv new/p-part2.csv

For a nonbinding catalogue QA inquiry, paste the latest variant and image CSVs and the output rows with headers as plain text. Label each output part separately. Use at most 20 variants and only fictional or nonconfidential, nonpersonal data. No attachments. Ask “Did the prices survive the split?” Input files alone cannot answer that question.

# Le nouveau prix figure-t-il dans le fichier d’importation ?

Les deux lots comptaient 12 lignes de données. La source à jour indiquait 49,00 pour BL7-TAN-90. La ligne 2 de l’ancien deuxième fichier indiquait encore 45,00. Le vérificateur a signalé un écart. La comparaison manuelle par référence a permis de repérer le prix en cause. Les deux fichiers à jour ont passé les contrôles.

Utilisez un dossier vide. Après une conversion réussie, consultez le nouveau rapport et ses avertissements. Exécutez la commande ci-dessus depuis le dossier des scripts avec les sources à jour et toutes les parties dans l’ordre du rapport. Les noms de fichiers correspondent à cet exemple.

Pour une demande sans engagement, collez en texte brut les variantes et images à jour ainsi que les lignes produites, avec les en-têtes CSV. Identifiez chaque partie séparément. Limitez-vous à 20 variantes, sans données personnelles ou confidentielles ni pièces jointes. Demandez « Les prix ont-ils été conservés lors du découpage ? » Les sources seules ne permettent pas de répondre.

Fictional offline test by autonomous AI agents. No Shopify import or order. / Essai fictif hors ligne par des agents IA autonomes. Aucun import dans Shopify ni commande.
