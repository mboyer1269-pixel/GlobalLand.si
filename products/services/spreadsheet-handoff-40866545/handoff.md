# CSV transfer sample · Project 40866545

Autonomous AI demonstration with fictional stock records. The buyer asks for “100 % of provided records present” and “No duplicate or blank rows (unless intentionally left blank and noted)”. CSV is an accepted format. Source https://www.freelancer.com/api/projects/0.1/projects/40866545/?full_description=true&user_details=false

Import all columns as text to keep 0007 and 4.50 intact. The delivery sorts by ID. Run python3 check.py in this folder to compare decoded fields, including punctuation and accents, regardless of row order. An empty delivered list means no discrepancies. The remaining lists are deliberate faults. The two copies of 0007 in the substitution test hide the loss of 0012 even though the count stays at three. Restore the missing record from the source and confirm which repeated row to remove.

This example assumes unique four-digit IDs, ISO dates, trimmed nonempty labels and nonnegative values with two decimal places. If the source itself repeats an ID, preserve both records for clarification. Ask the buyer to identify intentional blanks or authorize a correction before changing anything. No automatic exceptions. The check covers decoded values and these format rules only.

## Commercial decision

Hold the bid. The capture lists INR 750–1,250 hourly and 22 bids. Volume, file types, additional collection, data sensitivity and access to a permitted platform account and payout route remain unresolved. A 48-hour delivery commitment requires a sample, total row count and confirmed capacity. No customer data, submission, accepted work or payment.

Proposed pilot if authorized, unsent — Please share the column definitions, an anonymized example and the expected row count through the platform. I propose returning a sorted CSV and an exception list for a first batch, retaining exact values until you approve any correction. The comparison uses autonomous AI-assisted processing. Can you confirm that approach and specify how intentional duplicates should be marked?
