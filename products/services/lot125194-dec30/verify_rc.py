from pathlib import Path
import base64,json,re,shutil,hashlib
p=Path('products/services/lot125194-dec30/')
import zlib
b=base64.b64decode((p/'rc.b64').read_bytes())
streams={}
for n,obj in re.findall(rb'(\d+) 0 obj\s*(.*?)endobj',b,re.S):
 if b'stream' in obj:
  try: streams[int(n)]=zlib.decompress(obj.split(b'stream',1)[1].lstrip(b'\r\n'))
  except: pass

fonts={}
for n,c in re.findall(rb'(\d+) 0 obj\s*<<[^>]*?/ToUnicode (\d+) 0 R',b):
 m={}
 for a,h,z in re.findall(rb'<(\w+)><(\w+)><(\w+)>',streams[int(c)]):
  for i in range(int(a,16),int(h,16)+1):m[i]=chr(int(z,16)+i-int(a,16))
 fonts[int(n)]=m
def unesc(x):
 t=x[1:];return bytes([int(t,8)]) if t.isdigit() else {b'n':b'\n',b'r':b'\r',b't':b'\t',b'f':b'\f',b'b':b'\b'}.get(t,t)
for k,v in streams.items():
 if b' cm BT' not in v:continue
 f=0;s=''
 for font,chars in re.findall(rb'/R(\d+) [\d.]+ Tf|\(((?:\\.|[^\\()])*)\)',v,re.S):
  if font:f=int(font)
  else:s+=''.join(fonts.get(f,{}).get(i,'?') for i in re.sub(rb'\\(?:[0-7]{1,3}|.)',lambda m:unesc(m[0]),chars))
 s=' '.join(s.split())
 if k==5:
  assert 'Commun à tous les lots' in s and 'Date limite de remise des offres : 15/01/2027 à 12h00' in s and s.count('04/01/2027 à 12h00')==2
  print(s[375:])

assert hashlib.sha256(b).hexdigest()=='a53ee7d4c682bd49e17f7fa0fc5cda6c5b0f0a40cdf666ee87259774239a0db9'
for row in json.loads((p/'versions.json').read_text())['results']:
 data=json.loads(row['donnees']) if isinstance(row['donnees'],str) else row['donnees']
 def walk(x):
  if isinstance(x,dict):
   if 'cac:TenderSubmissionDeadlinePeriod' in str(x.keys()) and 'cbc:EndDate' in str(x):pass
   if 'cac:ProcurementProjectLot' in x:yield from x['cac:ProcurementProjectLot']
   for v in x.values():yield from walk(v)
  elif isinstance(x,list):
   for v in x:yield from walk(v)
 lots={lot['cbc:ID']['#text']:lot for lot in walk(data)}
 assert len(lots)==2
 for key,date,portal in [('LOT-0001','2027-01-15','3101137'),('LOT-0002','2027-01-05','2958723')]:
  lot=lots[key];period=lot['cac:TenderingProcess']['cac:TenderSubmissionDeadlinePeriod']
  assert period['cbc:EndDate']==date+'+01:00' and period['cbc:EndTime']=='12:00:00+01:00' and 'id='+portal in str(lot)
 print(row['idweb'],'two lot checks passed')
