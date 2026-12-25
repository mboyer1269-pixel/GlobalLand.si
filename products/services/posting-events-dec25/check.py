import json
from pathlib import Path
from collections import Counter
# Fictional authorized event register and two usage exports. Event IDs are local references.
register=[('007','A','post'),('007','B','extension'),('008','C','post')]
def compare(rows):
 expected=Counter((job,event) for job,event,kind in register)
 actual=Counter(rows)
 return dict(same_jobs={j for j,e in expected}=={j for j,e in actual},same_rows=len(register)==len(rows),missing=sorted((expected-actual).elements()),unexpected=sorted((actual-expected).elements()))
bad=compare([('007','A'),('008','C'),('008','C')])
good=compare([('008','C'),('007','B'),('007','A')])
assert bad==dict(same_jobs=True,same_rows=True,missing=[('007','B')],unexpected=[('008','C')])
assert not good['missing'] and not good['unexpected']
Path(__file__).with_name('result.json').write_text(json.dumps(dict(first=bad,corrected=good),indent=2))
