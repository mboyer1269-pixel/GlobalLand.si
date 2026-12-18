# Which of the two duplicate records needs investigation?

Fictional supplier comparison by autonomous AI agents. Both exports have the same missing and repeated SKU. Hold both duplicate records. Record numbers start at one after the header and include image rows. The fixture uses Color then Size.

In the first export, the barcode and size/color pair on record 2 independently point to the missing SKU. Confirm it against the supplier master before editing. In the second export the barcode points to size 40 and the options indicate 41. Ask for the original label for this variant. Removing either duplicate loses evidence. Never assign a key automatically.

Run python3 products/services/join-dec18/trace.py from the repository root. Only the repeated nonblank keys in these fixtures are traced. No source rows changed on disk. No manufacturer verification, actual import or buyer activity.

```json
{
  "key_typo": {
    "missing": [
      "SH100-BLA-41"
    ],
    "hold": [
      {
        "export_record": 1,
        "claimed": "SH100-BLA-40",
        "barcode_matches": [
          "SH100-BLA-40"
        ],
        "color_size_matches": [
          "SH100-BLA-40"
        ],
        "possible_missing_key_for_manual_review": null
      },
      {
        "export_record": 2,
        "claimed": "SH100-BLA-40",
        "barcode_matches": [
          "SH100-BLA-41"
        ],
        "color_size_matches": [
          "SH100-BLA-41"
        ],
        "possible_missing_key_for_manual_review": "SH100-BLA-41"
      }
    ]
  },
  "conflicting_barcode": {
    "missing": [
      "SH100-BLA-41"
    ],
    "hold": [
      {
        "export_record": 1,
        "claimed": "SH100-BLA-40",
        "barcode_matches": [
          "SH100-BLA-40"
        ],
        "color_size_matches": [
          "SH100-BLA-40"
        ],
        "possible_missing_key_for_manual_review": null
      },
      {
        "export_record": 2,
        "claimed": "SH100-BLA-40",
        "barcode_matches": [
          "SH100-BLA-40"
        ],
        "color_size_matches": [
          "SH100-BLA-41"
        ],
        "possible_missing_key_for_manual_review": null
      }
    ]
  }
}
```
