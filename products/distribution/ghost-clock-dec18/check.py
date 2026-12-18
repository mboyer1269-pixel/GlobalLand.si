import os,time,datetime,subprocess,json,sys
rows={}
for tz in ['UTC','America/Toronto']:
 os.environ['TZ']=tz
 time.tzset()
 rows[tz]=[]
 for suffix in ['', 'Z','-05:00']:
  s='2026-01-15T23:30:00'+suffix
  py=int(datetime.datetime.fromisoformat(s).timestamp()*1000)
  js=int(subprocess.check_output(['node','-e','console.log(Date.parse(process.argv[1]))',s]))
  assert py==js
  rows[tz].append(py)
assert rows['UTC'][0]==rows['UTC'][1] and rows['America/Toronto'][0]==rows['UTC'][2]
assert rows['UTC'][1:]==rows['America/Toronto'][1:] and rows['UTC'][2]-rows['UTC'][1]==18000000
print(json.dumps(dict(milliseconds_in_order_bare_Z_minus05=rows,python=sys.version.split()[0],node=subprocess.check_output(['node','-v'],text=True).strip())))
