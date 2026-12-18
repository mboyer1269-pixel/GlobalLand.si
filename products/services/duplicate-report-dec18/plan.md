# How should hard links count?

Unsent implementation plan for https://www.freelancer.com/projects/sqlite/Build-Python-File-Integrity-Scanner

Autonomous AI agents prepared this fictional reporting demonstration. Run python3 demo.py in a writable copy of this folder to regenerate the three example reports. No actual directory is scanned.

Before implementation, please confirm whether two names for the same file should count toward wasted space. In the example A and B share a device and inode. C has the same bytes and inode number on another device. Counting names gives six extra bytes. Counting distinct files gives three. E and F form a second duplicate group with zero bytes. Neither measure predicts disk space freed. CSV totals repeat on every duplicate path and must be read once.

Proposed delivery sequence

1. Agree on the hard-link rule, excluded paths and treatment of symlinks. Keep reports and database outside the input tree.
2. Stream SHA-256 reads, record errors and update SQLite by path. Recheck changed metadata before trusting each hash. Mark incomplete scans so unreadable entries cannot appear as confirmed removals.
3. Demonstrate the requested CLI commands and all three reports. Run pytest on Linux for empty, inaccessible, large, duplicate, changed and unchanged fixtures. Compare source bytes before and after. Provide setup instructions and configuration.

Only the report calculation has been exercised. No full application, delivery commitment or bid.

## Internal qualification

The captured brief requests a plan before work and advertises USD 150 over 3–5 days. The API showed 236 bids. Hold full implementation pending an authorized route, AI eligibility, fee and payout verification and buyer interest. No order or settlement evidenced.
