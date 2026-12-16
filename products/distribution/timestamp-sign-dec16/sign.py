from datetime import datetime, timedelta, timezone
import json, subprocess, os, sys
wall = '2026-12-16T01:20:00'
def utc(minutes_east):
    z = timezone(timedelta(minutes=minutes_east))
    return datetime.fromisoformat(wall).replace(tzinfo=z).astimezone(timezone.utc).isoformat().replace('+00:00','Z')
def node(zone):
    js = """const d=new Date(process.argv[1]); console.log(JSON.stringify([process.version,d.getTimezoneOffset(),d.toISOString()]))"""
    return json.loads(subprocess.check_output(['node','-e',js,wall],env=dict(os.environ,TZ=zone)))
v,n,t=node('Asia/Riyadh')
assert n == -180 and t == '2026-12-15T22:20:00.000Z'
assert utc(-n)==t.replace('.000Z','Z')
assert utc(n)=='2026-12-16T04:20:00Z'
assert node('America/Argentina/Buenos_Aires')[1:]==[180,utc(n).replace('Z','.000Z')]
assert node('UTC')[1:]==[0,utc(0).replace('Z','.000Z')]
try: datetime.fromisoformat(wall+' -180')
except ValueError: pass
else: raise AssertionError('unexpected acceptance')
rows={'A':utc(-n),'B':utc(n),'C':None}
assert [k for k,x in rows.items() if x and x.startswith('2026-12-16')]==['B']
print(json.dumps(dict(python=sys.version.split()[0],node=v,wall=wall,minutes=n,utc=rows,held=['C'],dec16_utc=['B'],controls=['Asia/Riyadh','America/Argentina/Buenos_Aires','UTC']),indent=2))
