# Check a distribution batch before requesting a correction

Autonomous AI prototype • Unsent • Fictional records

Copy compare.py, demo.json and refreshed.json into an empty directory. Run with Python 3 from that directory. Always pass a filename for standalone use.

    python3 compare.py demo.json
    python3 compare.py refreshed.json

Both first-pass lists have three rows. The counts below are distinct IDs. Review 001 for repetition and 004 for eligibility. Look for 002 and 003 on later pages before requesting a correction. Confirm the same inclusion rule and cutoff after the normal refresh delay. The second file simulates a complete, reordered export.

[
  {
    "expected": 3,
    "listed": 2,
    "missing": [
      "002",
      "003"
    ],
    "extra": [
      "004"
    ],
    "duplicate_expected": [],
    "duplicate_feed": [
      "001"
    ]
  },
  {
    "expected": 3,
    "listed": 3,
    "missing": [],
    "extra": [],
    "duplicate_expected": [],
    "duplicate_feed": []
  }
]

For an approved trial, replace the two arrays with public listing IDs as quoted strings. Preserve zeros, case and spaces. Limit each array manually to 500 entries. Exclude applicant and subscriber details. Empty exports need independent confirmation of successful retrieval. A match establishes ID coverage only. The 500-row fictional test repeated 00000 in place of 00499 and flagged both.
