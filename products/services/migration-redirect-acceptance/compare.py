import csv
import json
from pathlib import Path
import sys


def read_mapping(filename):
    mapping = {}
    with Path(filename).open(encoding='utf-8-sig', newline='') as stream:
        reader = csv.reader(stream, strict=True)
        if next(reader, None) != ['source', 'target']:
            raise ValueError(f'{Path(filename).name}: expected source,target header')
        for row in reader:
            if len(row) != 2 or any(not item or item != item.strip() for item in row):
                raise ValueError(f'{Path(filename).name}: invalid row ending at line {reader.line_num}')
            source, target = row
            if source in mapping:
                raise ValueError(f'{Path(filename).name}: duplicate source ending at line {reader.line_num}')
            mapping[source] = target
    return mapping


def main(argv):
    try:
        if len(argv) != 2:
            raise ValueError('usage: compare.py expected.csv actual.csv')
        expected, actual = map(read_mapping, argv)
    except (OSError, UnicodeError, csv.Error, ValueError) as error:
        print(json.dumps([{'status': 'INVALID', 'detail': str(error)}]))
        return 2
    findings = []
    for source, target in sorted(expected.items()):
        if source not in actual:
            findings.append({'status': 'MISSING', 'source': source, 'expected': target})
        elif actual[source] != target:
            findings.append({'status': 'WRONG_TARGET', 'source': source, 'expected': target, 'actual': actual[source]})
    for source in sorted(actual.keys() - expected.keys()):
        findings.append({'status': 'EXTRA', 'source': source, 'actual': actual[source]})
    print(json.dumps(findings or [{'status': 'PASS', 'mapping_count': len(expected)}]))
    return int(bool(findings))


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
