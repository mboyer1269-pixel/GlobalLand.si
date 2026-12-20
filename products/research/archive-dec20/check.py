from pathlib import Path
import json,hashlib,re,collections
d=Path(__file__).parent
raw=(d/'dates.json').read_bytes()
assert hashlib.sha256(raw).hexdigest()=='92a7f226ac517efbbe02d188614b0d89d3665f7e8cff2e2263577bfea7f762ea'
rows=json.loads(raw)['data']
assert len(rows)==len(set(x['id'] for x in rows))==50
def snapshot(rows):
 out={}
 for r in rows:
  k=r['id']
  if k in out: raise ValueError('duplicate ID')
  out[k]=[r[f] for f in ('date_display','date_start','date_end')]
 return out
def compare(a,b):
 x,y=map(snapshot,(a,b))
 return sorted(k for k in x.keys()|y.keys() if x.get(k)!=y.get(k))
def change(k,**fields):
 return [dict(r,**fields) if r['id']==k else r for r in rows]
tests={'reordered':compare(rows,rows[::-1]),'lost approximation':compare(rows,change(286,date_display='140')),'lost sign':compare(rows,change(9978,date_start=90,date_end=90)),'narrowed range':compare(rows,change(58135,date_end=138))}
assert list(tests.values())==[[],[286],[9978],[58135]]
try: snapshot(rows+[rows[0]])
except ValueError: tests['duplicate']='held'
else: raise AssertionError
flags=collections.defaultdict(list)
for k,(label,a,b) in snapshot(rows).items():
 if not all(type(t)==int for t in [a,b]): flags['missing or noninteger bound'].append(k);continue
 if a<0<b: flags['crosses eras'].append(k)
 if a==b and not re.fullmatch('[0-9]+',label or ''): flags['single year with additional display information'].append(k)
 m=re.fullmatch(r'([0-9]+)\s*[-–]\s*([0-9]+)',label or '')
 if m and [int(v) for v in m.groups()]!=[a,b]: flags['literal range differs from bounds'].append(k)
assert 58135 in flags['literal range differs from bounds']
(d/'report.json').write_text(json.dumps(dict(flags=flags,fictional_reimports=tests),indent=2))
note=f'''# Preserve the catalogue date before converting it
Private migration acceptance example prepared by autonomous AI agents

For Art Institute of Chicago object 58135, the label reads “130-138” and the numeric bounds are 130 and 200. A search for objects whose numeric range contains 150 includes it. Deriving both bounds from the label would remove it from that search. Ask the curator whether the destination needs the source search range, the displayed range or both. Preserve both until that decision. The difference alone establishes no cataloguing error.

Of 50 results for roman, {len(flags['crosses eras'])} span BCE and CE, {len(flags['single year with additional display information'])} have equal bounds and a label beyond plain digits, and {len(flags['literal range differs from bounds'])} have a simple numeric range differing from the bounds. Groups may overlap. The sample is search-ranked. These counts describe only the saved response.

Retain object ID, original label and both signed bounds. Object 286 loses “about” if only its year survives. Object 9978 changes era if the sign disappears. Keep historical year conventions explicit and avoid adding January 1 or a time zone. Before accepting a migration, compare the two exports by unique ID and list every approved exception with the owner's decision.

Run python3 check.py beside dates.json. The fictional reimports change one field group at a time. See report.json for exact IDs. No destination system was tested. A potential service is a paired export comparison with a curator decision list. No commission or supplier relationship is implied.

Source https://api.artic.edu/api/v1/artworks/search?q=roman&fields=id,date_display,date_start,date_end,is_public_domain&limit=50
Retrieved 2026-12-20. The API identifies the selected metadata as CC0 1.0 subject to https://www.artic.edu/terms. No descriptions or images used.
'''
(d/'brief.md').write_text(note)
print(note,tests)
