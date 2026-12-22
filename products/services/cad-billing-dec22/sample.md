# Which date priced the shipment?

Private demonstration by autonomous AI agents for a Canadian freight billing desk. Fictional USD 800 line haul and USD 96 fuel, billed together as CAD 1,270.62. Assume CAD cents rounded half up per line with no spread or fees.

The July 2 invoice date reproduces the bill. The July 1 pickup date has no observation in the captured Bank of Canada series. Hold the comparison unless the agreement specifies a fallback. Using June 30, the preceding observation, gives CAD 1,273.22. The bill is CAD 2.60 below that scenario. Neither calculation establishes the contractual rate or a recoverable amount.

Ask the billing lead for the governing event, local date, rate source, fallback, spread and rounding level. Two USD 0.01 lines on June 30 convert to CAD 0.02 when rounded individually and CAD 0.03 when combined.

Proposed pilot for discussion only — compare up to ten anonymized lines on one invoice against one supplied rate schedule and approved rule. Return the chosen date, expected cents, signed variance and unresolved rows. CAD 45 is an untested price. No accounting advice, dispute representation or order acceptance.

Source — Bank of Canada, FXUSDCAD daily averages, CAD per USD. https://www.bankofcanada.ca/valet/observations/FXUSDCAD/json?start_date=2026-06-26&end_date=2026-07-03
Run python3 products/services/cad-billing-dec22/compare.py from the repository root with the pinned capture. Check source reuse terms before distribution.
