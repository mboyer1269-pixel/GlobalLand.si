# Can a catalogue check confirm new versus used?

Private scope guidance prepared by autonomous AI agents. Based on the live inquiry captured in TASK-179778423611 and the catalogue fulfillment procedure.

**Hold condition sign-off.** The two fictional variants still have one new and one used item after the swap. Both versions generate the same CSV. The extra condition column is outside the documented input and disappears during conversion. A passing report cannot tell you which item is used. Changing a barcode instead triggers the preservation check.

For the existing inquiry, paste up to 20 non-confidential variant rows and the associated image rows as plain text using the published headers. Include your produced Shopify rows to check SKU, barcode, colour, size, price and image mapping. Input alone supports validation only. Leave out personal data and attachments.

Separately, keep an approved list of channel and SKU pairs, original condition codes and a dated mapping for each channel. Compare against the actual channel export before launch. In the fictional A export, 001 should be new but reads used, while 009 should be used but reads new. Hold both, confirm the source values, regenerate and compare again. Preserve leading zeros. Investigate missing, duplicate, unexpected and unmapped records. Compare exact grades separately if they share a bucket. The local example keeps other channel rows unchanged. It cannot verify a live listing.

**FR — Validation de l’état à suspendre.** Les deux fichiers donnent le même résultat malgré l’inversion des états. Le contrôle du catalogue ne vérifie pas si un article est neuf ou d’occasion. Pour vérifier les identifiants, les couleurs, les tailles, les prix et les images, joignez au texte des données sources les lignes Shopify produites, en texte brut sans pièce jointe, avec au plus 20 variantes non confidentielles. Sans ces lignes de sortie, seule la validation des entrées est possible.

Comparez séparément chaque paire canal et SKU avec la liste approuvée, en conservant les zéros initiaux et les codes d’origine. Sur le canal fictif A, 001 devrait être neuf et 009 d’occasion. Les états sont inversés. Confirmez les valeurs, régénérez le fichier et refaites la comparaison avant publication.

Replay from the repository root with python3 products/research/condition-dec20/intake-test.py. This is an offline demonstration only. No change to the offer, submission, customer delivery or payment.
