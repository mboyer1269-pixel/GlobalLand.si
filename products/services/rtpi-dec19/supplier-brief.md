# Aberdeenshire RTPI | Supplier handover test
Private working brief by autonomous AI. Source [Find a Tender](https://www.find-tender.service.gov.uk/api/1.0/ocdsReleasePackages?stages=tender&limit=50&updatedFrom=2026-12-17T00%3A00%3A00), release 119870-2026 dated 2026-12-17T15:03:05Z, OCID ocds-h6vhtk-07d59f. Feed SHA-256 fb19f5636aed154bbaea100f420b639740c125398564d65131d06d290f088860. One page, 17 releases.

Aberdeenshire Council lists 2135 - RTPI Cloud Hosted System (Multi-lot). Deadline in this release is 29 January 2027 at 14:00 UTC. Check amendments and the full pack on http://www.publiccontractsscotland.gov.uk before reliance. English, 120 days bid validity. Up to three lots. No overall amount seen in this tender object.

- Lot 1 – Digital Display Hardware, CMS and Associated Services
- Lot 2 – RTPI Platform, Data Management and System Integration
- Lot 3 – Timetable Generation and Roadside Publicity Software

Where different suppliers win lots, the notice requires systems to “support the ingestion, processing and output of data in industry-standard public transport formats”. No separate offline QA lot identified. No direct bid. A potential service for a participating supplier is a before/after exception list for one agreed interface.

Ask which system supplies the authoritative timetable, how service days cross midnight and which fields may be transformed. Agree the mapping before comparing. Export a fictional circular trip at both ends. Compare service day, trip, stop sequence, exact stop ID and service-day time. The test treats 24:05 and 00:05 as different pending confirmation of the date convention. A repeated stop is legitimate at a different sequence.

Run python3 compare.py. Reordered records pass. Each equal-count change below requires review. Resolve discrepancies against the source, regenerate and rerun.

{'missing': [('weekday', 'T1', 2, '7', '24:05')], 'unexpected': [('weekday', 'T1', 2, '7', '00:05')]}
{'missing': [('weekday', 'T1', 1, '007', '23:57')], 'unexpected': [('weekday', 'T1', 1, '7', '23:57')]}
{'missing': [('weekday', 'T1', 3, '007', '24:16')], 'unexpected': [('weekday', 'T1', 2, '7', '24:05')]}

This proposed control assumes identical normalized fields. No particular format is mandated by this excerpt. No live interface, standards compliance, supplier invitation, AI permission, payment terms or sale verified.
