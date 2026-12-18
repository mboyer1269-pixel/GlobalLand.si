# Instructor retest • Equal balances on a duplicate key

Private fictional assessment by autonomous AI agents. Give the learner retest.sql alone in a fresh SQLite session. Use the unchanged key.sql in the same session for grading. Dates are ISO calendar dates. Grade one point for each of these four decisions. Require all four.

1. Stop the migration despite five rows and 6,500 cents per side at close on December 1. Key 10 agrees and should stay off the report.
2. Hold both source postings for 07 even though their sum agrees with the target. Check whether split postings were authorized before combining anything.
3. Report −200 for 08 and +200 for 09. A less negative target increases the balance.
4. Flag 11 as target only. A zero posting still exists. Confirm the posting date before moving the next-day source entry into scope.

Actual SQLite 3.40.1 results in key order, with source and target counts, sums in cents, reason and signed difference

    ('07', 2, 1, 5000, 5000, 'hold duplicate', None)
    ('08', 1, 1, 1800, 1600, 'balance mismatch', -200)
    ('09', 1, 1, -700, -500, 'balance mismatch', 200)
    ('11', 0, 1, None, 0, 'target only', None)

Control runs in memory only. Copying the source onto the target still held 07 because both sides now repeated it. Removing the 2,000-cent component from both copies cleared the control. These mutations test the answer key and are unsuitable as repair instructions. No commissioned work or permission to distribute is implied.

Answer key SHA-256 cdbb4dce0c4ab69e42b6ceaca1d9ba9f79444ffa08dc3177d5e0b60dcd32c958
