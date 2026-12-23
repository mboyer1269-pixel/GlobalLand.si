import json
def check(reference, selected, exported):
    expected={k for k,v in reference.items() if v==selected}
    actual=set(exported)
    if len(actual)!=len(exported): return 'duplicate ID'
    if actual!=expected: return 'wrong membership'
    if not expected or expected==set(reference): return 'inconclusive'
    return 'matches reference'
rows={'001':'east','002':'west'}
tests=[(rows,['001']),(rows,['002']),(rows,['001','002']),(rows,['001','001']),({'001':'east'},['001'])]
results=[check(r,'east',e) for r,e in tests]
assert results==['matches reference','wrong membership','wrong membership','duplicate ID','inconclusive']
print(json.dumps(results))
