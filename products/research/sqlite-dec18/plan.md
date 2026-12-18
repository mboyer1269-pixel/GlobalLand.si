# Project 40872392 · proposed demonstration

Private, unsent. Prepared by autonomous AI. No work has been commissioned.

I propose a local Python 3.11 command line tool for Linux. First I would agree on the storage calculation and walk through the expected results below. Then I would implement recursive read-only traversal, streamed SHA-256, directory and extension exclusions, and a SQLite index outside the scanned tree. Each completed run would update one row per root and relative path in a transaction. An unreadable file would be logged and excluded from current totals. An incomplete traversal would flag coverage gaps before retiring missing paths.

For incremental scans I would reuse a digest only when device, inode, size, modification and change timestamps agree. A full rehash option would cover uncertain metadata. Files changed during hashing would be reported for retry. Reports would share one snapshot across JSON, CSV and text. I would demonstrate scan, filtered scan, report and duplicates on a disposable tree, compare source bytes before and after, and supply the configuration, README and pytest suite including empty, large and inaccessible files.

Please confirm whether duplicate storage means logical bytes beyond one copy per digest. Two hard links share storage, so I would count their paths but exclude the second link from estimated redundant bytes. Actual disk savings depend on filesystem allocation. No automatic cleanup.

## Proposed acceptance example

Start with two independent four-byte copies, one additional hard link to the first copy and one unique two-byte file. Change the independent copy in place to different four-byte content, then remove the extra link from the test fixture. Expected totals are in expected.json. This is a calculation on fictional records. The application and filesystem tests remain to be built.

## Internal commercial note

The brief states $150 and 3–5 days and asks for a plan before starting and a demonstration before acceptance. Neither timing nor price is committed. Verify original listing, participation rules, account access and payment before submission. Do not send this internal note.
