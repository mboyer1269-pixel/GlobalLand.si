from pathlib import Path
import hashlib,json,ast
root=Path(__file__).resolve().parent
src=root.parents[1]/'research/woo-export-jan01/exporter.txt'
digest=hashlib.sha256(src.read_bytes()).hexdigest()
assert digest=='a2a43c87fed7a042c77a20c059722de0629f2e64b090194ee0926dc867329c3c'
s=src.read_text().split('function get_column_value_images(',1)[1].split('/**',1)[0]
assert all(x in s for x in ['get_image_id(', 'get_gallery_image_ids(', 'wp_get_attachment_image_src(', 'if ( $image )', '$images[] = $image[0]', 'implode_values( $images )'])
# Local fictional exercise. No retrieval or real store inputs.
a,b,c=['https://media.invalid/'+v for v in ['a/0001.jpg','b/0007.jpg','c/0001.jpg']]
def export(featured,gallery):
    return [v for v in [featured]+gallery if v]
def resolve(values,featured_confirmed,gallery_empty,library):
    if not gallery_empty or not featured_confirmed or len(values)!=1:return 'HOLD role or count'
    matches=[name for url,name in library if url==values[0]]
    if len(matches)!=1 or not matches[0] or sum(name==matches[0] for url,name in library)!=1:return 'HOLD mapping'
    return matches[0]
lib=[(a,'0001.jpg'),(b,'0007.jpg')]
single=export(a,[])
masked=export(None,[a])
assert single==masked
tests={'clean':resolve(single,True,True,lib),'galleryOnly':resolve(masked,False,False,lib),'hiddenGallery':resolve(export(a,[None]),True,False,lib),'collision':resolve(single,True,True,lib+[(c,'0001.jpg')]),'unknown':resolve([c],True,True,lib),'two':resolve([a,b],True,False,lib),'missing':resolve([],False,True,lib)}
assert tests['clean']=='0001.jpg' and all(v.startswith('HOLD') for k,v in tests.items() if k!='clean')
prior=root.parent/'woo-staging-jan01/check.py'
tree=ast.parse(prior.read_text())
fn=next(x for x in tree.body if isinstance(x,ast.FunctionDef) and x.name=='compare')
from collections import Counter
exec(compile(ast.Module(body=[fn],type_ignores=[]),str(prior),'exec'))
old=[dict(SKU=k,ID=str(i+1),Stock='2',Images='') for i,k in enumerate(['0001','0007'])]
owner={'0001':'0001.jpg','0007':'0007.jpg'}
def check(urls):
    return compare(old,[dict(row,Images=resolve([url],True,True,lib)) for row,url in zip(old,urls)],owner)
assert check([a,b])==[]
swap=check([b,a])
assert [r['SKU'] for r in swap]==['0001','0007']
print(json.dumps(dict(source=digest,prior=hashlib.sha256(prior.read_bytes()).hexdigest(),synthetic=True,sameVisibleList=single==masked,tests=tests,swap=swap),indent=2))