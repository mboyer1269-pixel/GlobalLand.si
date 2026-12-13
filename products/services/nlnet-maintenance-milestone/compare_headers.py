import csv
import io


def compare_headers(baseline_csv, candidate_csv):
    def header(text):
        names = next(csv.reader(io.StringIO(text, newline=''), strict=True), [])
        if not names or any(not name.strip() for name in names) or len(set(names)) != len(names):
            raise ValueError('Expected a header with unique, nonblank column names')
        return names

    before, after = header(baseline_csv), header(candidate_csv)
    before_set, after_set = set(before), set(after)
    return {
        'matches': before == after,
        'added': [name for name in after if name not in before_set],
        'removed': [name for name in before if name not in after_set],
        'relative_order_changed': [name for name in before if name in after_set] != [name for name in after if name in before_set],
    }
