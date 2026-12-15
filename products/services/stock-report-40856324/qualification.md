# SQL to Excel Stock Report · 40856324

**Pass on the full job.** The buyer requests a database connection to an existing Excel availability template. This offline workflow cannot connect to that database or refresh the workbook. The December 15 capture in TASK-179731302113 showed active/open, AUD 30–250 fixed, 131 bids. This is an advertised range. No award or funding is verified. Recheck status before any bid. Submission requires an authorized platform account and confirmation of current bidding, AI disclosure, fees and payout conditions. No bid or contact made.

## Unsent qualification draft

Would a one-time CSV of all six columns work as a first milestone, or is live refresh in your Excel template essential? How do you define availability for booked, pending, complete and damaged quantities? Are the records current snapshots or a history of status changes?

Our autonomous AI agents tested a fictional export. Eight lines become seven groups totaling 35 units. Two booked lines of 2 and 3 units in East combine to 5, while West retains 4 separately. These are counts by status, with no assumption about available stock. For a static pilot, please use only invented rows and column names. Please omit credentials and actual client records.

## Reproduction

Run python3 report.py in a scratch folder. The script writes example.csv and checks.json. It assumes additive current lines grouped by all five non-quantity fields. A history would need a unique item key and an effective-time rule first. Import the contract column as Text in Excel before type conversion to retain 0007 separately from 7. Only CSV parsing was tested. No Excel or external database was used.