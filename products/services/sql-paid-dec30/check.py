import sqlite3
def migrate(c):
    with c:
        c.execute('BEGIN IMMEDIATE')
        c.execute('CREATE UNIQUE INDEX one_code ON item(tenant, code)')
        c.execute('PRAGMA user_version=1')
c=sqlite3.connect(':memory:')
c.executescript("CREATE TABLE item(id INTEGER PRIMARY KEY,tenant TEXT NOT NULL,code TEXT NOT NULL); INSERT INTO item VALUES(1,'A','007'),(2,'A','007'),(3,'B','007');")
def state():
    return (c.execute('PRAGMA user_version').fetchone()[0],len(c.execute('PRAGMA index_list(item)').fetchall()),c.execute('SELECT * FROM item ORDER BY id').fetchall())
before=state()
try: migrate(c)
except sqlite3.IntegrityError: pass
else: raise AssertionError('duplicate accepted')
assert state()==before
print(sqlite3.sqlite_version,'rollback',state())
with c: c.execute("UPDATE item SET code='008' WHERE id=2")
expected=state()[2]
migrate(c)
assert state()==(1,1,expected)
print('owner-corrected fixture',state())
