import json,sys
from pathlib import Path
def check(tree, refs):
    if tree.get('truncated') is not False:
        raise ValueError('Need a complete tree')
    paths={i['path'] for i in tree['tree'] if i['type']=='blob' and i['mode'] in ('100644','100755')}
    result=[]
    for ref in refs:
        if not ref or any(x in ('','.','..') for x in ref.split('/')):
            raise ValueError('Expected exact repository-relative paths')
        matches=sorted(x for x in paths if x.split('/')[-1]==ref.split('/')[-1])
        result.append(dict(reference=ref,present=ref in paths,review_candidates=[] if ref in paths else matches))
    return dict(tree=tree['sha'],references=result)
if __name__=='__main__':
    print(json.dumps(check(json.loads(Path(sys.argv[1]).read_text()),sys.argv[2:]),indent=2))
