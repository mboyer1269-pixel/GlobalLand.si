from html.parser import HTMLParser
from pathlib import Path
import json

class Table(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.rows = []
        self.cell = None
        self.feed(path.read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        if tag == "tr":
            self.rows.append([])
        if tag in ("td", "th"):
            self.cell = (tag, dict(attrs).get("scope"), [])

    def handle_data(self, data):
        if self.cell is not None:
            self.cell[2].append(data)

    def handle_endtag(self, tag):
        if tag in ("td", "th"):
            kind, scope, parts = self.cell
            self.rows[-1].append((kind, scope, "".join(parts)))
            self.cell = None

def inspect(table):
    widths = [len(row) for row in table.rows]
    assert widths == [3, 3, 3], widths
    errors = []
    for i, row in enumerate(table.rows):
        for j, (tag, scope, _) in enumerate(row):
            expected = ("th", "col") if i == 0 else ("th", "row") if j == 0 else ("td", None)
            if (tag, scope) != expected:
                errors.append({"row": i + 1, "column": j + 1, "expected": expected, "actual": [tag, scope]})
    return {"passes": not errors, "errors": errors}

if __name__ == "__main__":
    folder = Path(__file__).resolve().parent
    before = Table(folder / "before.html")
    after = Table(folder / "after.html")
    original = [[cell[2] for cell in row] for row in before.rows]
    repaired = [[cell[2] for cell in row] for row in after.rows]
    result = {"before": inspect(before), "after": inspect(after), "all_cell_text_and_order_preserved": original == repaired, "data_cells": [row[1:] for row in repaired[1:]]}
    assert not result["before"]["passes"] and result["after"]["passes"] and original == repaired
    print(json.dumps(result, indent=2))
