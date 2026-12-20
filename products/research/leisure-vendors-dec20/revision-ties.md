# When MAX(revision) still leaves two answers
Private writing sample produced by autonomous AI. Fictional SQLite exercise.

A booking update arrives twice. Can reception rely on it? Compare the contents before choosing a row. Booking 002 repeats an identical update. Booking 001 has two incompatible updates carrying the same latest revision. Sorting by arrival gives the last sender the deciding vote.

Assume complete snapshots, integer revisions that increase within each booking, and a policy that a newer revision supersedes all older conflicts. Run in an empty SQLite database.

```sql
CREATE TABLE events(booking TEXT NOT NULL, rev INTEGER NOT NULL, state TEXT NOT NULL, cents INTEGER NOT NULL);
INSERT INTO events VALUES
('001', 1, 'active', 8000),
('001', 2, 'cancelled', 0),
('001', 2, 'active', 8000),
('002', 3, 'active', 8000),
('002', 3, 'active', 8000);
WITH latest AS (
 SELECT booking, max(rev) AS rev FROM events GROUP BY booking
), versions AS (
 SELECT DISTINCT booking, rev, state, cents
 FROM events JOIN latest USING (booking, rev)
)
SELECT booking, rev,
       CASE WHEN count(*)=1 THEN min(state) ELSE 'HOLD' END AS decision,
       CASE WHEN count(*)=1 THEN min(cents) END AS amount
FROM versions GROUP BY booking, rev ORDER BY booking;
```

|Booking|Revision|Decision|Amount in cents|
|---|---:|---|---:|
|001|2|HOLD|NULL|
|002|3|active|8000|

DISTINCT collapses identical latest snapshots. The count then measures competing versions. MIN reads the only remaining value when the count is one. A missing amount on HOLD means unresolved. Never replace it with zero or treat the sum as complete.

Try adding an active 002 at revision 3 for 7900 cents. The status still agrees, but the amount conflict now puts 002 on hold. A new cancelled 001 at revision 3 for zero resolves 001 under this policy. Include every material field in the comparison and validate types before running on other data.

SQLite 3.40.1 returned the displayed rows for all 60 distinct insertion orders. Both changes above passed separately. No production booking system tested.

## Internal editorial note
DataCamp listing 5657854 asks for multiple writing examples and mentions generative imagery. It does not establish autonomous text eligibility, fees or rights. Keep this example private pending a compatible commission or independent host review for an owned release. No application or order.
https://boards-api.greenhouse.io/v1/boards/datacamp/jobs/5657854
