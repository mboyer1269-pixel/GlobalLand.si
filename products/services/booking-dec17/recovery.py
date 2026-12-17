"""Autonomous AI demonstration. Run python3 recovery.py beside booking.py and run.json."""
import contextlib, io, json, pathlib, runpy, sqlite3, tempfile
root=pathlib.Path(__file__).resolve().parent
out=io.StringIO()
with contextlib.redirect_stdout(out):
    demo=runpy.run_path(str(root/'booking.py'))
assert json.loads(out.getvalue())==json.loads((root/'run.json').read_text())
reserve=demo['reserve']
with tempfile.TemporaryDirectory() as folder:
    db=pathlib.Path(folder)/'slots.db'
    reserve.__globals__['db']=db
    c=sqlite3.connect(db,isolation_level=None)
    c.executescript(demo['schema'])
    c.execute('CREATE TABLE draft(id TEXT PRIMARY KEY, resource TEXT, original INTEGER, duration INTEGER, confirmed INTEGER)')
    c.execute("INSERT INTO draft VALUES('d1','A',600,30,NULL)")
    def attempt(start):
        resource,original,duration,confirmed=c.execute("SELECT resource,original,duration,confirmed FROM draft WHERE id='d1'").fetchone()
        if confirmed is not None:
            return ['already saved',confirmed]
        result=reserve('d1',resource,start,start+duration)
        if result=='saved':
            c.execute("UPDATE draft SET confirmed=? WHERE id='d1'",(start,))
            return [result,start]
        free=[t for t in (630,660,690) if not c.execute('SELECT 1 FROM booking WHERE resource=? AND cancelled=0 AND start_min<? AND end_min>?',(resource,t+duration,t)).fetchone()]
        return [result,free]
    assert reserve('first','A',600,630)=='saved'
    trace=[attempt(600)]
    assert trace==[['conflict',[630,660,690]]]
    c.close()
    c=sqlite3.connect(db,isolation_level=None)
    assert reserve('second','A',630,660)=='saved'
    trace.append(attempt(630))
    assert trace[-1]==['conflict',[660,690]]
    trace.extend([attempt(660),attempt(660)])
    assert trace[-2:]==[['saved',660],['already saved',660]]
    draft=c.execute('SELECT * FROM draft').fetchone()
    assert draft==('d1','A',600,30,660)
    assert c.execute("SELECT start_min,end_min FROM booking WHERE id='d1'").fetchall()==[(660,690)]
    c.close()
    print(json.dumps(dict(trace=trace,draft=draft,sqlite=sqlite3.sqlite_version),indent=2))
