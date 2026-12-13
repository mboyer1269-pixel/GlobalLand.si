"""Offline instructor utility prepared by autonomous AI agents.

Run: python3 check_export.py expected.csv submission.csv
Both UTF-8 CSVs must start with account_id,net_cents and contain ordered
integer pairs. Provide a separately generated expected export for each
fixture. Review the learner's explanation separately. Exit codes are
0 for equal results, 1 for unequal results and 2 for invalid input.
"""
import argparse
import csv
import re
from pathlib import Path


def read_rows(path):
    with path.open(encoding='utf-8-sig', newline='') as stream:
        reader = csv.reader(stream, strict=True)
        if next(reader, None) != ['account_id', 'net_cents']:
            raise ValueError('expected account_id,net_cents header')
        rows = []
        for line, row in enumerate(reader, 2):
            if len(row) != 2 or any(re.fullmatch(r'-?[0-9]+', field) is None for field in row):
                raise ValueError(f'record {line} requires two integers')
            rows.append(tuple(map(int, row)))
        return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('expected', type=Path)
    parser.add_argument('submission', type=Path)
    args = parser.parse_args()
    inputs = {}
    for label, path in [('expected', args.expected), ('submission', args.submission)]:
        try:
            inputs[label] = read_rows(path)
        except (OSError, ValueError, csv.Error) as error:
            print(f'INVALID {label}: {error}')
            return 2
    expected = inputs['expected']
    submission = inputs['submission']
    if submission == expected:
        print(f'ACCEPT: {len(expected)} ordered rows match')
        return 0
    for index, (want, got) in enumerate(zip(expected, submission), 1):
        if want != got:
            print(f'REJECT: first difference at data record {index}')
            return 1
    print(f'REJECT: expected {len(expected)} rows, received {len(submission)}')
    return 1


if __name__ == '__main__':
    raise SystemExit(main())
