from collections import Counter,defaultdict
from pathlib import PurePosixPath
import json

def compare(skus,photos):
    counts=Counter(skus)
    found=defaultdict(list)
    for path in photos:
        p=PurePosixPath(path)
        if p.suffix.lower()=='.jpg':
            found[p.stem].append(path)
    return [{'sku':k,'rows':counts[k],'photos':sorted(found[k]),'reason':why} for k in sorted(set(counts)|set(found)) if (why:='orphan photo' if not counts[k] else 'duplicate SKU' if counts[k]>1 else 'missing JPG' if not found[k] else 'multiple JPGs' if len(found[k])>1 else '')]

if __name__=='__main__':
    keys=[f'{n:04}' for n in range(1,5001)]
    paths=['stock/'+k+'.JPG' for k in keys]
    assert compare(keys,paths)==[]
    paths[6]='stock/7.JPG'
    paths[8]='archive/0008.jpg'
    issues=compare(keys,paths)
    assert [(x['sku'],x['reason']) for x in issues]==[('0007','missing JPG'),('0008','multiple JPGs'),('0009','missing JPG'),('7','orphan photo')]
    assert compare(['7','7'],['7.jpg'])[0]['reason']=='duplicate SKU'
    assert compare(['0007','7'],['0007.JPG','7.jpg'])==[]
    print(json.dumps(dict(fictional=True,sku_rows=len(keys),jpg_paths=len(paths),clean_exceptions=0,exceptions=issues),indent=2))
