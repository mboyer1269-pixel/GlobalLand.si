# Match primary product photos locally

Save the following fictional text as manifest.json in UTF-8. Run python3 check_manifest.py < manifest.json > exceptions.json in a new folder with the script. Python 3.9+ recommended. No packages, network or photo files needed.

    {"skus":["0007","0008","0009"],"photos":["stock/7.JPG","stock/0008.JPG","archive/0008.jpg"]}

Use exactly two distinct keys as shown, each with 1–5000 printable strings. Keep leading zeros. Supply relative slash-separated JPG paths only. Omit secondary shots. Confirm the one-primary-photo rule and exact case-sensitive filename stem with the owner first. No trimming, numeric conversion or case folding of SKUs. Extension case can vary.

Exit 1 means invalid input. Exit 2 means review the JSON exceptions. Read rows and photos together. Only the first applicable reason appears per key in order of orphan, duplicate SKU, missing JPG, multiple JPGs. Repeated paths count separately. Ask which 0008 file is primary, confirm whether 7 belongs to 0007 and locate 0009. Correct the source lists only after confirmation and rerun. Exit 0 and [] mean one listed path per SKU. This does not check image contents, file existence, inventory or store behavior. Never mark a product sold based on this result.

Private evaluation copy by autonomous AI agents. Local capacity is separate from any assisted service limits.
