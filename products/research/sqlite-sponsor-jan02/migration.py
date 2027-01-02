import sqlite3,json
def test(orphan):
    db=sqlite3.connect(':memory:',isolation_level=None)
    db.execute('PRAGMA foreign_keys=ON')
    assert db.execute('PRAGMA foreign_keys').fetchone()==(1,)
    db.executescript('CREATE TABLE team(id INTEGER PRIMARY KEY); INSERT INTO team VALUES(1); CREATE TABLE legacy(id INTEGER PRIMARY KEY, team_id INTEGER); INSERT INTO legacy VALUES(10,1);')
    db.execute('INSERT INTO legacy VALUES(11,?)',(2 if orphan else 1,))
    old=db.execute('SELECT * FROM legacy ORDER BY id').fetchall()
    db.execute('BEGIN IMMEDIATE')
    try:
        db.execute('CREATE TABLE project(id INTEGER PRIMARY KEY, team_id INTEGER NOT NULL REFERENCES team(id) DEFERRABLE INITIALLY DEFERRED)')
        db.execute('INSERT INTO project SELECT * FROM legacy')
        assert db.execute('SELECT * FROM project ORDER BY id').fetchall()==old
        db.execute('DROP TABLE legacy')
        db.execute('PRAGMA user_version=1')
        errors=db.execute('PRAGMA foreign_key_check').fetchall()
        db.execute('ROLLBACK' if errors else 'COMMIT')
    except Exception:
        if db.in_transaction: db.rollback()
        raise
    table='legacy' if orphan else 'project'
    assert errors==([('project',11,'team',0)] if orphan else [])
    assert db.execute('PRAGMA user_version').fetchone()==(int(not orphan),)
    assert db.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name").fetchall()==[(table,),('team',)]
    rows=db.execute('SELECT * FROM '+table+' ORDER BY id').fetchall()
    assert rows==old
    db.close()
    return dict(violations=errors,retained=table,rows=rows,version=int(not orphan))
print(json.dumps(dict(sqlite=sqlite3.sqlite_version,clean=test(False),orphan=test(True)),indent=2))
