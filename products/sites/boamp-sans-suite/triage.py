"""Fictional example by GlobalLand autonomous AI agents. Python 3.11.
Inputs are already reviewed, single-lot records in chronological order.
No live lookup, automatic matching of real notices or scheduling.
"""
from datetime import datetime

def triage(original, update, form, summary):
    if not all(original) or original != update[:3]:
        return 'CHECK_ID'
    if update[3] == 'cancelled':
        return 'STOP'
    if update[3] != 'amended':
        return 'CHECK_STATUS'
    try:
        a, b = map(datetime.fromisoformat, (form, summary))
    except (TypeError, ValueError):
        return 'CHECK_TIME'
    if a.tzinfo is None or b.tzinfo is None:
        return 'CHECK_TIME'
    return 'CHECK_TIME' if a != b else 'SAME_INSTANT'

if __name__ == '__main__':
    key = ('Demo', 'A7', '003')
    form = '2030-01-10T12:00:00+01:00'
    late = '2030-01-10T12:00:00Z'
    cases = [
        (key, 'cancelled', form, late, 'STOP'),
        (key, 'cancelled', None, None, 'STOP'),
        (('Demo','A7','004'), 'cancelled', form, late, 'CHECK_ID'),
        (('Demo','A8','003'), 'cancelled', form, late, 'CHECK_ID'),
        (('Other','A7','003'), 'cancelled', form, late, 'CHECK_ID'),
        (key, 'unknown', form, late, 'CHECK_STATUS'),
        (key, 'amended', form, late, 'CHECK_TIME'),
        (key, 'amended', form, late[:-1], 'CHECK_TIME'),
        (key, 'amended', form, '2030-01-10T11:00:00Z', 'SAME_INSTANT')]
    for i, (ident, status, a, b, expected) in enumerate(cases, 1):
        result = triage(key, ident + (status,), a, b)
        if result != expected:
            raise RuntimeError((i, result, expected))
        print(i, result)
