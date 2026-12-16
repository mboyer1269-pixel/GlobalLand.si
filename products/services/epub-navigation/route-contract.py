import json
from pathlib import Path
from copy import deepcopy
r=json.loads(Path(__file__).with_name('result.json').read_text())
def inspect(route,links):
    findings=[]
    if route!=['start.xhtml','end.xhtml']: findings.append('PRIMARY')
    if links['nav.xhtml']!=['start.xhtml','end.xhtml']: findings.append('CONTENTS')
    if links['start.xhtml']!=['hint.xhtml']: findings.append('CLUE')
    if links['hint.xhtml']!=['start.xhtml']: findings.append('RETURN')
    return findings
for label,page,target,expected in [('reference',None,None,[]),('wrong return','hint.xhtml','end.xhtml',['RETURN']),('clue bypass','start.xhtml','end.xhtml',['CLUE']),('contents error','nav.xhtml','hint.xhtml',['CONTENTS']),('linear change',None,None,['PRIMARY'])]:
    links=deepcopy(r['links'])
    if page: links[page][0]=target
    assert all(t in links for row in links.values() for t in row)
    result=inspect(r['without_attribute'] if label=='linear change' else r['primary'],links)
    assert result==expected
    print(label,'|',','.join(result) or 'PASS')
