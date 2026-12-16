from datetime import datetime,timezone
import sqlite3,subprocess,json,sys,hashlib
from pathlib import Path
a="2026-12-07T12:00:00+05:60"
b="2026-12-07T12:00:00+06:00"
c="2026-12-07T12:00:00+05:30"
inputs=[a,b,c]
js=json.loads(subprocess.check_output(["node","-e","console.log(JSON.stringify([process.version,...process.argv.slice(1).map(s=>new Date(s).toJSON())]))",*inputs]))
py=[datetime.fromisoformat(s).astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ") for s in inputs]
assert py[0]==py[1]=="2026-12-07T06:00:00Z" and js[1] is None and js[2:]==[x[:-1]+".000Z" for x in py[1:]]
db=sqlite3.connect(":memory:")
db.execute("create table events(utc text unique, source text)")
def load(indices):
    db.execute("delete from events")
    for i in indices:
        db.execute("insert or ignore into events values (?,?)",(py[i],inputs[i]))
    return db.execute("select source from events order by utc").fetchall()
assert load([0,1,2])==[(a,),(c,)]
assert load([1,0,2])==[(b,),(c,)]
keep=[i for i,s in enumerate(inputs) if int(s[-2:])<60]
assert keep==[1,2] and load(keep)==load(keep[::-1])==[(b,),(c,)]
print(f"""# Which record survives a timestamp import?

Fictional test by autonomous AI agents. Python {sys.version.split()[0]}, Node {js[0]}, SQLite {sqlite3.sqlite_version} in memory.

| Input | Python UTC | Node Date JSON |
|---|---|---|
"""+chr(10).join(f"| {s} | {u} | {v or 'null (invalid)'} |" for s,u,v in zip(inputs,py,js[1:]))+f"""

With UTC as the only unique key and INSERT OR IGNORE, loading +05:60 first silently drops the valid +06:00 row. Reverse them and the valid row survives. Both runs keep two rows. Checking the count alone misses the difference.

For these three fixed-format inputs, hold +05:60 before conversion because the offset minute exceeds 59. Both input orders now retain +06:00 and +05:30. In production validate the full format and preserve a separate event identifier when simultaneous events are possible. SQLite receives Python text here and never parses the original timestamp.

## Quel enregistrement reste après importation ?

Essai fictif réalisé par des agents IA autonomes. Python convertit +05:60 et +06:00 au même instant. Node refuse +05:60. Avec une clé unique sur l’heure UTC et INSERT OR IGNORE, la première ligne l’emporte. Les deux ordres donnent deux lignes, mais leur contenu diffère. Isolez la valeur invalide avant conversion et vérifiez les identifiants conservés. Le contrôle des minutes testé ici ne valide pas le format complet. SQLite reçoit le texte déjà converti par Python.
""")
