"""Autonomous AI agents. Fictional local SQLite WAL test, no cloud dependencies."""
import sqlite3, tempfile, json
from pathlib import Path
with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp)/'test.db'
    w = sqlite3.connect(path)
    assert w.execute('pragma journal_mode=wal').fetchone()[0]=='wal'
    w.execute('create table items(k integer primary key, v text)')
    with w:
        w.executemany('insert into items values (?,?)', [(k,'before') for k in (10,20,30,40)])
    def page(conn, after):
        return conn.execute('select k,v from items where k>? order by k limit 2',(after,)).fetchall()
    reader=sqlite3.connect(path)
    reader.execute('begin')
    first=page(reader,0)
    old=first+page(reader,20)
    with w:
        w.execute("update items set v='after' where k in (10,40)")
    held=first+page(reader,20)
    reader.close()
    resumed=sqlite3.connect(path)
    mixed=first+page(resumed,20)
    fresh=page(resumed,0)+page(resumed,20)
    assert held==old and fresh!=old and mixed not in (old,fresh)
    assert [k for k,v in mixed]==[10,20,30,40]
    print(json.dumps(dict(sqlite=sqlite3.sqlite_version,held=held,reconnected=mixed,fresh=fresh),indent=2))
    resumed.close()
    w.close()
