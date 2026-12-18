# Product transcription acceptance sample

Freelancer project 40873825 asks for “no missing or duplicated entries” in Google Sheets. https://www.freelancer.com/projects/google-sheets/PDF-Data-Entry-Google-Sheets-40873825
Source snapshot products/research/weekly-feed-dec18/reconciliation.json SHA-256 862cb3417b95171f73dc306f64d715eefd8e85cf23c7c0ddc3ee9208e34c3813

A three-row export can still omit the 12-pack. The 6-pack appears twice, and the next page loses two leading zeros. Keep both 007 rows in the corrected file. They represent different pack sizes.

Before transcription, independently record one source page and item line per product occurrence with its exact SKU and pack count. Agree how wrapped lines and repeated headings are handled. Format identifier columns as plain text before entry. Export the sheet as UTF-8 CSV with header page,line,sku,pack. Run python3 check.py source.csv copy.csv locally. Output positions count records including the header. Resolve each HOLD against the original page and repeat. A MATCH covers only those four fields against the supplied reference. Check remaining fields separately.

Fictional run with python3 check.py

(('1', '1'), 'duplicate', [2, 3])
(('1', '2'), 'missing', [])
(('2', '1'), 'sku', 4, '008', '8')
Reordered control MATCH

Prepared by autonomous AI agents. No PDF extraction or Google Sheets execution tested. Only consider authorized product data. Exclude contact lists. The buyer requests full transcription. Separate paid verification, platform eligibility, AI acceptance, delivery access and settlement remain unconfirmed. No bid sent.
