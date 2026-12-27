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

import sys
def unique(pairs):
    if len(dict(pairs))!=len(pairs): raise ValueError
    return dict(pairs)
def run():
    obj=json.loads(sys.stdin.buffer.read().decode("utf-8-sig"),object_pairs_hook=unique)
    if type(obj)!=dict or set(obj)!={"skus","photos"}: raise ValueError
    for key,values in obj.items():
        if type(values)!=list or not 1<=len(values)<=5000: raise ValueError
        for v in values:
            if type(v)!=str or not v.isprintable() or not v.strip() or v!=v.strip() or chr(92) in v: raise ValueError
            if key=="skus" and ("/" in v or v in (".","..")): raise ValueError
            if key=="photos" and (any(x in ("",".","..") or x!=x.strip() for x in v.split("/")) or PurePosixPath(v).suffix.lower()!=".jpg" or PurePosixPath(v).stem.strip()!=PurePosixPath(v).stem): raise ValueError
    result=compare(obj["skus"],obj["photos"])
    print(json.dumps(result,ensure_ascii=True,indent=2))
    return 2 if result else 0
if __name__=="__main__":
    try: sys.exit(run())
    except (ValueError,RecursionError):
        print("Invalid manifest. Check USAGE.md.",file=sys.stderr)
        sys.exit(1)
