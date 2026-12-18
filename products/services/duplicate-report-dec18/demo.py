from pathlib import Path
import sqlite3,hashlib,csv,json,sys
def report(rows):
    db=sqlite3.connect(':memory:')
    db.execute('create table files(path text primary key, digest text, bytes integer, dev integer, ino integer)')
    db.executemany('insert into files values (?,?,?,?,?)',rows)
    n,size=db.execute('select count(*),coalesce(sum(bytes),0) from files').fetchone()
    groups=[]
    for digest,b in db.execute('select digest,bytes from files group by digest,bytes having count(*)>1 order by digest'):
        entries=list(db.execute('select path,dev,ino from files where digest=? and bytes=? order by path',(digest,b)))
        groups.append(dict(sha256=digest,paths=[p for p,d,i in entries],extra_path_bytes=b*(len(entries)-1),extra_distinct_file_bytes=b*(len(set((d,i) for p,d,i in entries))-1)))
    return dict(paths=n,logical_bytes=size,groups=len(groups),extra_path_bytes=sum(g['extra_path_bytes'] for g in groups),extra_distinct_file_bytes=sum(g['extra_distinct_file_bytes'] for g in groups),duplicates=groups)
def run(out):
    fixtures=[('A',b'abc',1,10),('B',b'abc',1,10),('C',b'abc',2,10),('D',b'other',1,11),('E',b'',1,12),('F',b'',1,13)]
    rows=[(p,hashlib.sha256(data).hexdigest(),len(data),dev,ino) for p,data,dev,ino in fixtures]
    r=report(rows)
    assert report([])['groups']==0 and report(rows[::-1])==r
    assert report(rows[:2])['extra_distinct_file_bytes']==0 and report(rows[2:5])['groups']==0
    assert list(r.values())[:5]==[6,14,2,6,3]
    assert sorted(g['paths'] for g in r['duplicates'])==[['A','B','C'],['E','F']]
    (out/'example.json').write_text(json.dumps(r,indent=2)+'\n')
    summary={k:v for k,v in r.items() if k!='duplicates'}
    with (out/'example.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow([*summary,'sha256','path'])
        for g in r['duplicates']:
            for p in g['paths']:w.writerow([*summary.values(),g['sha256'],p])
    with (out/'example.csv').open() as f:
        parsed=list(csv.DictReader(f))
    assert sorted(x['path'] for x in parsed)==list('ABCEF') and all(int(x[k])==v for k,v in summary.items() for x in parsed)
    assert json.loads((out/'example.json').read_text())==r
    (out/'example.txt').write_text('\n'.join(f'{k} = {v}' for k,v in summary.items())+'\n'+'\n'.join(g['sha256']+' '+', '.join(g['paths']) for g in r['duplicates'])+'\n')
    print(sqlite3.sqlite_version,(out/'example.txt').read_text())
if __name__=='__main__':run(Path(__file__).parent)
