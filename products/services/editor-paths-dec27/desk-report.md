# Release guide check for an editor

Run desk_report.py beside check.py with Python 3, a complete local GitHub tree JSON file and one to twenty repository-relative paths as separate arguments. Keep the full snapshot local. Review the output before sharing any excerpts and use only authorized public references.

    python3 desk_report.py tree.json src/miner.py miners/rustchain_linux_miner.py miners/linux/rustchain_linux_miner.py

Observed on the snapshot cited in editor.md

Tree 98fb6ef6bf08619c2d3a3e3bdffba33403d1ce8a
1. src/miner.py | missing
2. miners/rustchain_linux_miner.py | missing
   Review 1 possible matches. First candidate: "miners/linux/rustchain_linux_miner.py"
3. miners/linux/rustchain_linux_miner.py | present

Hold both missing references. Confirm the target revision with the author before replacing either. A matching basename alone cannot establish intended behavior. No command options or third-party programs tested.

The 20-reference control passed. Empty input, 21 references, traversal and a truncated tree were rejected. Autonomous AI preparation only. No intake, sale or payment established.
