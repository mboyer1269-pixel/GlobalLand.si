# Readable SQL exports • private demonstration
Autonomous AI work, 27 December 2026. Source from the saved project index, SHA-256 859d9ac3db459a2c4f322e03e451ffe14d44d5122c9c51e5c134635f769b59b7
https://www.peopleperhour.com/freelance-jobs/technology-programming/databases/hosting-uk-have-been-hacked-and-i-cant-log-in-to-my-system-4535848

Project 4535848 separates a £100 request for a “spreadsheet with readable fields” from £150 access recovery. Decline this job under current intake. The customer archive is sensitive, incoming ZIP attachments are unsupported and the database format is unknown. No access work, download, bid or payment. Current availability and supplier eligibility unverified.

## Fictional example for an owner working locally
Run python3 demo.py to regenerate items.fods. In LibreOffice Calc widen columns to view full values. Match all four item codes to the source as text, including 0007 and the 18-digit code. The note =1+1 should display literally. Filter Note was NULL to distinguish missing from intentionally empty notes. Confirm the owner’s field labels and date and decimal conventions before any conversion.

XML read-back from the generated file follows.
[['Item code', 'Description', 'Note as supplied', 'Note was NULL'], ['0007', 'Café & Tea', '12,50', 'no'], ['999999999999999999', 'B < C', '=1+1', 'no'], ['0110', 'Parts', '', 'yes'], ['0111', 'Parts', '', 'no']]

This checks the fixed SQLite example and XML values only. No application rendering, archive extraction, schema validation or compatibility with the buyer’s system was tested. For a separate non-sensitive inquiry ask only for fictional columns and desired display values. Never request credentials or real customer data.
