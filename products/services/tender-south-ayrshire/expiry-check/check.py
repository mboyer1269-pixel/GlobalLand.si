import argparse
import json
from pathlib import Path
import re

NOTICE = b'106518-2026'
DEADLINE = b'DTSTART:20261218T120000Z'
CALENDAR = 'tender-deadlines.ics'
PAGE_FILES = {'index.html', 'preview.html'}
EVENT = re.compile(rb'(?m)^BEGIN:VEVENT\r\n.*?^END:VEVENT\r\n', re.S)


def inventory(directory):
    return {p.relative_to(directory).as_posix(): p.read_bytes() for p in directory.rglob('*') if p.is_file()}


def main():
    parser = argparse.ArgumentParser(description='Check an isolated South Ayrshire expiry candidate against its baseline.')
    parser.add_argument('baseline', type=Path)
    parser.add_argument('candidate', type=Path)
    args = parser.parse_args()
    baseline = inventory(args.baseline)
    candidate = inventory(args.candidate)
    added = sorted(candidate.keys() - baseline.keys())
    removed = sorted(baseline.keys() - candidate.keys())
    changed = sorted(name for name in baseline.keys() & candidate.keys() if baseline[name] != candidate[name])
    stale = sorted(name for name, data in candidate.items() if NOTICE in data or b'south ayrshire' in data.lower())
    calendar = baseline.get(CALENDAR, b'')
    events = [event for event in EVENT.finditer(calendar) if NOTICE in event.group() and DEADLINE in event.group().split(b'\r\n')]
    calendar_matches = False
    if len(events) == 1:
        event = events[0]
        calendar_matches = candidate.get(CALENDAR) == calendar[:event.start()] + calendar[event.end():]
    ok = (PAGE_FILES | {CALENDAR}) <= baseline.keys() and not (added or removed or stale) and set(changed) <= (PAGE_FILES | {CALENDAR}) and calendar_matches
    print(json.dumps({'passed': ok, 'added': added, 'removed': removed, 'changed': changed, 'stale_reference_files': stale, 'matching_baseline_events': len(events), 'calendar_exact_deletion': calendar_matches, 'manual_review': 'Inspect every changed HTML span, including bilingual offer wording and notice references without the exact ID.'}))
    return 0 if ok else 1


if __name__ == '__main__':
    raise SystemExit(main())
