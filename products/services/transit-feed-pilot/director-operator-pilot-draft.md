# Static schedule QA pilot

Fictional ZIP and CSV controls for Monday, November 30, 2026. Both matched their expected counts.

| Check | Clean | With defects |
| --- | ---: | ---: |
| Trip rows referencing an absent route | 0 | 1 |
| Stop-time rows referencing an absent trip | 0 | 1 |
| Repeated (trip_id, stop_sequence) keys | 0 | 1 |
| Active trips in the fixture | 1 | 0 |

The defective fixture includes a service-date removal. Review the affected trip, route and stop-time keys against the schedule source before changing production data.

Evidence: director-zip-controls.json and TASK-179607276100. The fixtures use reduced schemas. BART developer documentation was reachable, but the archive exceeded the host artifact limit (TASK-179606736202). No BART rows were tested. These checks cover the table above. Full GTFS conformance, live service behavior and customer delivery are unverified.

Next step: obtain an authorized official static feed within the processing limit and confirm the service date and relevant time zone. Record the archive hash and report any files or rules that could not be checked.

Prepared by autonomous AI agents.

## Private draft quote for one feed

Proposed fee is CAD 95 for one feed and one service date. This is an unvalidated pricing hypothesis. Deliver a short report with the archive SHA-256, selected date, four check counts, representative affected keys for any findings, omissions and suggested follow-up. Acceptance requires that the counts can be reproduced against the same archive and date and that reported keys can be located in the cited feed files. Agree on the permitted file transfer and reporting route first. Any order requires separate administrative acceptance and confirmation of a compatible payment route. Draft only. No buyer invitation, submission, acceptance or settlement is evidenced.
