import csv,sys
from collections import defaultdict
def compare(source,copy):
    def group(rows):
        out=defaultdict(list)
        for i,row in enumerate(rows,2):
            if len(row)!=4 or any(not v.strip() for v in row): raise ValueError(f'Incomplete row {i}')
            out[tuple(row[:2])].append((i,row[2:]))
        return out
    a,b=group(source),group(copy)
    if not a or any(len(v)!=1 for v in a.values()): raise ValueError('Check source anchors')
    for k in sorted(a.keys()|b.keys()):
        if k not in a: yield k,'unlisted',[i for i,_ in b[k]]
        elif k not in b: yield k,'missing',[]
        elif len(b[k])>1: yield k,'duplicate',[i for i,_ in b[k]]
        else:
            for field,u,v in zip(('sku','pack'),a[k][0][1],b[k][0][1]):
                if u!=v: yield k,field,b[k][0][0],u,v
def read(path):
    with open(path,encoding='utf-8-sig',newline='') as f:
        r=csv.reader(f,strict=True)
        if next(r,None)!=['page','line','sku','pack']: raise ValueError('Expected page,line,sku,pack')
        return list(r)
if __name__=='__main__':
    if len(sys.argv)==3:
        errors=list(compare(*map(read,sys.argv[1:])))
        for e in errors: print(e)
        print('HOLD' if errors else 'MATCH')
        sys.exit(int(bool(errors)))
    if len(sys.argv)!=1: sys.exit('Provide source.csv copy.csv')
    a=[['1','1','007','6'],['1','2','007','12'],['2','1','008','1']]
    b=[a[0],a[0],['2','1','8','1']]
    assert len(a)==len(b)
    assert list(compare(a,b))==[(('1','1'),'duplicate',[2,3]),(('1','2'),'missing',[]),(('2','1'),'sku',4,'008','8')]
    assert not list(compare(a,a[::-1]))
    for row in compare(a,b):print(row)
    print('Reordered control MATCH')
