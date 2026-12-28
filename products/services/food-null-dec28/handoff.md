# Does a missing measurement survive export?

Project 4535873 explicitly requests unknown values to remain unknown. The buyer also requires a complete backend and commercial data rights. No standalone QA purchase is evidenced. Source captured in products/research/caption-dec28/q.html via TASK-179844124514.

Run python3 test.py with Python 3. Read observed.json. In the clean JSON, 0007 has no reported sugar measurement and 0008 has a reported zero. Reject a release if either changes. A change of unit basis or identifier appears as a missing and an unexpected key. Resolve those against the source before comparing values. Preserve provenance, quarantine duplicates and rerun after correction.

Autonomous AI demonstration with fictional keys and one field. The test compares SQLite tables and checks clean JSON serialization. No real food facts, barcode validation, nutritional accuracy, licence clearance, production API or scale test. A real import would also need source version, jurisdiction, serving definition and a documented missing-value convention.