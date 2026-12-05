"""Compare the verified served calendar with the private expiry candidate."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re


def events(text):
    unfolded = re.sub(r"\r?\n[ \t]", "", text)
    return Counter(re.findall(r"^BEGIN:VEVENT\n.*?^END:VEVENT$", unfolded, re.M | re.S))


def expiry_checks(baseline, candidate):
    before = events(baseline)
    after = events(candidate)
    expired = Counter({event: count for event, count in before.items()
                       if re.search(r"105246-2026|North Ayrshire", event, re.I)})
    return {
        "baseline_contains_one_expired_event": sum(expired.values()) == 1,
        "baseline_contains_surviving_event": bool(before - expired),
        "candidate_has_calendar_envelope": candidate.startswith("BEGIN:VCALENDAR\n") and candidate.rstrip().endswith("END:VCALENDAR"),
        "candidate_keeps_exact_surviving_events": after == before - expired,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("served_baseline", type=Path)
    parser.add_argument("private_candidate", type=Path)
    args = parser.parse_args()
    result = expiry_checks(args.served_baseline.read_text(encoding="utf-8"),
                           args.private_candidate.read_text(encoding="utf-8"))
    print(json.dumps(result, indent=2))
    raise SystemExit(0 if all(result.values()) else 1)
