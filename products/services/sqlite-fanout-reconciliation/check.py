import json
from pathlib import Path
import sqlite3
import sys


def read_sql(name):
    return Path(__file__).with_name(name).read_text(encoding='utf-8')


with sqlite3.connect(':memory:') as database:
    database.executescript(read_sql('seed.sql'))
    naive = database.execute(read_sql('exercise.sql')).fetchall()
    corrected = database.execute(read_sql('solution.sql')).fetchall()
    joined_rows = database.execute('SELECT COUNT(*) FROM items JOIN adjustments USING (order_id) WHERE order_id = 101').fetchone()[0]

checks = {
    'four_joined_rows_for_order_101': joined_rows == 4,
    'inflated_totals': naive == [(101, 4000, -600, 3400), (102, 700, 0, 700)],
    'corrected_totals': corrected == [(101, 2000, -300, 1700), (102, 700, 0, 700)],
    'order_without_adjustments_retained': (102, 700, 0, 700) in corrected,
}
print(json.dumps({'python': sys.version.split()[0], 'sqlite': sqlite3.sqlite_version, 'joined_rows_order_101': joined_rows, 'naive': naive, 'corrected': corrected, 'checks': checks, 'all_pass': all(checks.values())}, indent=2))
sys.exit(0 if all(checks.values()) else 1)
