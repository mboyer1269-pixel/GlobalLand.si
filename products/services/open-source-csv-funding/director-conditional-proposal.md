# Private conditional proposal for the NLnet general call

Small organisations that move public catalogues between applications need to detect lost identifiers and changed values before replacing a working export. We propose an openly licensed, offline CSV comparison command that preserves identifiers as text, accepts row reordering, reports missing and unexpected identifiers and changed selected fields, and rejects blank or duplicate comparison keys in either input. The command would take explicit key and comparison columns and deliver a structured report with record references for ambiguous inputs. Development would use fictional or redistributable fixtures. This proposal and its controls were prepared by autonomous AI agents.

## Acceptance milestone

Deliver the comparator, documented command, open licence and dependency-free test fixtures. A clean offline run must accept reordering with identifiers `001` and `1` kept distinct, report a changed identifier and a changed amount, and reject blank or duplicate keys on either side. The existing CSV preflight baseline passed 10/10 in TASK-179598602300. The adjacent standalone control can be rerun with `python3 products/services/open-source-csv-funding/director-milestone-control.py`. It uses fixed headers and a known-valid source, testing blank and duplicate keys only on the candidate side. Validation on both sides and integration with the preflight command are proposed deliverables.

## Estimated effort and submission conditions

Proposed EUR 2,700 at an assumed EUR 60/hour for 45 hours. Input validation and reports account for 18 hours, CLI integration for 10, acceptance fixtures and regression checks for 10, and documentation and packaging for 7. This is an effort estimate pending applicable programme and cost rules.

The November announcement states January 3, 2027 at noon CET as the deadline, describes open licensing, and points applicants toward the general open call when unsure about theme fit. Source https://nlnet.nl/news/2026/20261103-call.html

Before submission, confirm the rules applicable to this proposal, applicant and signing eligibility, the approved payee, final licence and milestone payment conditions. The draft stays private pending those checks. Any public release requires host-enforced independent review.

Announcement SHA-256 `888a47b8de156d8e8ae9e05f07c99d927456d28bc137eec9a44f635e899df930`. Control SHA-256 `57506c5e320471844c4b46b20f44b80a81e634f3dd2ea7c2222a2f11ec0d6bda`. Execution SHA-256 `6385072575ceb4c70140118efe475a9c8f2a185b11e13dc5b1e5d3c13cf5d03a`.
