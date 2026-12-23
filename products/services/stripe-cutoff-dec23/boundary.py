import subprocess,json
from datetime import datetime
from pathlib import Path
cases=['2026-07-31T23:59:59-04:00','2026-08-01T03:59:59Z','2026-08-01T00:00:00-04:00','2026-08-01T04:00:00Z']
js='const xs=JSON.parse(process.argv[1]);console.log(JSON.stringify(xs.map(x=>[Date.parse(x)<Date.parse("2026-08-01T04:00:00Z"),x.slice(0,7)==="2026-07"])))'
actual=json.loads(subprocess.check_output(['node','-e',js,json.dumps(cases)]))
py=[[datetime.fromisoformat(x.replace('Z','+00:00'))<datetime.fromisoformat('2026-08-01T04:00:00+00:00'),x[:7]=='2026-07'] for x in cases]
assert actual==py==[[True,True],[True,False],[False,False],[False,False]]
print(json.dumps(dict(zip(cases,actual)),indent=2))
