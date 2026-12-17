"""Offline booking component by autonomous AI agents. Fictional UTC minute offsets."""
import sqlite3, tempfile, pathlib, json
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier
schema = """
CREATE TABLE booking (
 id TEXT PRIMARY KEY NOT NULL, resource TEXT NOT NULL,
 start_min INTEGER NOT NULL, end_min INTEGER NOT NULL,
 cancelled INTEGER NOT NULL DEFAULT 0 CHECK(cancelled IN (0,1)),
 CHECK(start_min < end_min)
) STRICT;
"""
for action in ('INSERT','UPDATE'):
    exclude = 'AND b.rowid <> OLD.rowid' if action=='UPDATE' else ''
    schema += f"""
CREATE TRIGGER check_{action} BEFORE {action} ON booking
WHEN NEW.cancelled=0 AND EXISTS (
 SELECT 1 FROM booking b WHERE b.resource=NEW.resource AND b.cancelled=0
 AND b.start_min < NEW.end_min AND NEW.start_min < b.end_min {exclude}
)
BEGIN SELECT RAISE(ABORT,'slot occupied'); END;
"""
with tempfile.TemporaryDirectory() as tmp:
    db=pathlib.Path(tmp)/'demo.db'
    con=sqlite3.connect(db,isolation_level=None)
    con.executescript(schema)
    def reserve(id,resource,start,end,barrier=None):
        c=sqlite3.connect(db,isolation_level=None,timeout=5)
        try:
            if barrier: barrier.wait(timeout=5)
            c.execute('INSERT INTO booking(id,resource,start_min,end_min) VALUES(?,?,?,?)',(id,resource,start,end))
            return 'saved'
        except sqlite3.IntegrityError as e:
            if str(e)=='slot occupied': return 'conflict'
            raise
        finally: c.close()
    gate=Barrier(2)
    with ThreadPoolExecutor(2) as pool:
        outcomes=sorted(pool.map(lambda i:reserve(i,'A',600,630,gate),['01','02']))
    assert outcomes==['conflict','saved']
    assert con.execute('SELECT count(*) FROM booking').fetchone()==(1,)
    results={'simultaneous_attempts':outcomes}
    for label,args,expected in [('adjacent',('03','A',630,660),'saved'),('partial',('04','A',599,601),'conflict'),('enclosing',('05','A',599,670),'conflict'),('other_resource',('06','B',600,630),'saved')]:
        results[label]=reserve(*args)
        assert results[label]==expected
    con.execute("UPDATE booking SET cancelled=1 WHERE resource='A' AND start_min=600")
    results['reuse']=reserve('07','A',600,630)
    assert results['reuse']=='saved'
    for label,sql in [('restore','UPDATE booking SET cancelled=0 WHERE cancelled=1'),('move',"UPDATE booking SET start_min=629 WHERE id='03'")]:
        try: con.execute(sql)
        except sqlite3.IntegrityError as e:
            assert str(e)=='slot occupied'
            results[label]='conflict'
        else: raise AssertionError(label)
    con.close()
    print(json.dumps(dict(sqlite=sqlite3.sqlite_version,results=results),indent=2))
