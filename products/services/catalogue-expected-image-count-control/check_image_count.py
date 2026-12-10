import argparse
import csv
import json
from pathlib import Path

parser = argparse.ArgumentParser(description="Compare supplied image rows with a count from the full export.")
parser.add_argument("images", type=Path)
parser.add_argument("style")
parser.add_argument("--expected", type=int)
args = parser.parse_args()
if args.expected is not None and args.expected < 0:
    parser.error("expected count must be nonnegative")
with args.images.open(encoding="utf-8-sig", newline="") as stream:
    rows = csv.DictReader(stream, strict=True)
    if not rows.fieldnames or rows.fieldnames.count("style_id") != 1:
        parser.error("image CSV must have exactly one style_id column")
    supplied = 0
    for row in rows:
        if None in row or None in row.values():
            parser.error("image CSV row width does not match its header")
        supplied += row["style_id"] == args.style
status = "unknown" if args.expected is None else ("match" if supplied == args.expected else "mismatch")
print(json.dumps(dict(style=args.style, supplied=supplied, expected=args.expected, status=status)))
raise SystemExit({"match": 0, "mismatch": 1, "unknown": 3}[status])
