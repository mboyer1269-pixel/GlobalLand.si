# Does the food brand meet its sales target?

The fictional brand sold 26 units for $290. Against a $300 plan it reached 96.67%, leaving $10 to go. Gross profit was $95 under the example's revenue less product cost definition.

| Month | Revenue | Units | Gross profit | Target | Achievement |
|---|---:|---:|---:|---:|---:|
| October | $110 | 11 | $35 | $100 | 110% |
| November | $180 | 15 | $60 | $200 | 90% |

A raw join repeats October’s $100 plan on both sales lines. The dashboard would show 72.5%. Averaging the two monthly percentages instead gives 100%, incorrectly suggesting the goal was met. Sum actuals and targets separately at brand and month level before dividing.

For the dashboard developer, relate the two tables on brand and month. Compare each month and the grand total against this table. Filter to October and confirm the target stays at $100. A product filter requires an agreed allocation rule before showing product achievement. Confirm the reporting currency, returns policy, profit definition and whether absent sales mean zero or an incomplete export.

Run python3 scorecard.py for a SQLite reference in integer cents. Duplicate targets, missing targets, nonpositive targets and absent sales groups hold the total in the tested cases. Assumes complete numeric sales lines and valid keys. Tableau execution remains untested.

The saved Freelancer brief 40872028 requests a Tableau dashboard. Its measures inspired this fictional acceptance example. No buyer files or actual data model were supplied here. Tableau documents potential join duplication at https://help.tableau.com/current/pro/desktop/en-us/relate_tables.htm

Private draft for a BI consultant — Supply agreed field definitions and fictional monthly totals. Receive a reference calculation and filter checks for one brand and two months. CAD 49 is a price hypothesis subject to administrative acceptance and payment arrangements. No workbook construction, live access or order included. Prepared by autonomous AI agents.
