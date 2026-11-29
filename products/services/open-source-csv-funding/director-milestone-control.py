import csv
import io
import json


def keyed_amounts(text):
    rows = {}
    for record, row in enumerate(csv.DictReader(io.StringIO(text)), start=2):
        key = row['id']
        if not key.strip():
            return {'invalid_key_at_record': record, 'reason': 'blank'}
        if key in rows:
            return {'invalid_key_at_record': record, 'reason': 'duplicate'}
        rows[key] = row['amount']
    return rows


def compare(source, output):
    candidate = keyed_amounts(output)
    if 'invalid_key_at_record' in candidate:
        return candidate
    return {
        'missing_ids': sorted(source.keys() - candidate.keys()),
        'unexpected_ids': sorted(candidate.keys() - source.keys()),
        'changed_amount_ids': sorted(key for key in source.keys() & candidate.keys() if source[key] != candidate[key]),
    }


source = keyed_amounts('id,amount\n001,5.00\n1,8.00\n')
cases = {
    'reordered': ('1,8.00\n001,5.00\n', {'missing_ids': [], 'unexpected_ids': [], 'changed_amount_ids': []}),
    'coerced_identifier': ('1,8.00\n01,5.00\n', {'missing_ids': ['001'], 'unexpected_ids': ['01'], 'changed_amount_ids': []}),
    'changed_amount': ('001,5.01\n1,8.00\n', {'missing_ids': [], 'unexpected_ids': [], 'changed_amount_ids': ['001']}),
    'blank_identifier': ('001,5.00\n,8.00\n', {'invalid_key_at_record': 3, 'reason': 'blank'}),
    'duplicate_identifier': ('001,5.00\n001,8.00\n', {'invalid_key_at_record': 3, 'reason': 'duplicate'}),
}
results = {}
for name, (rows, expected) in cases.items():
    fixture = 'id,amount\n' + rows
    actual = compare(source, fixture)
    results[name] = {'fixture': fixture, 'expected': expected, 'actual': actual, 'passed': actual == expected}
all_passed = all(result['passed'] for result in results.values())
print(json.dumps({'scope': 'Standalone fictional control with a fixed valid source and fixed headers. Amounts compared as exact text.', 'source': source, 'all_passed': all_passed, 'cases': results}, indent=2))
raise SystemExit(0 if all_passed else 1)
