import csv,sys
def compare(stream):
 r=csv.reader(stream,strict=True)
 if next(r)!=['period','segment','gross_cents','refund_cents']:raise ValueError('header')
 a={'A':{},'B':{}}
 for p,k,g,f in r:
  if not k.strip() or k in a[p] or not all(v.isascii() and v.isdigit() for v in (g,f)):raise ValueError('invalid or duplicate aggregate')
  a[p][k]=(int(g),int(f),int(g)-int(f))
 if not a['A'] or a['A'].keys()!=a['B'].keys():raise ValueError('confirm missing segments')
 return {k:[a['A'][k][2],a['B'][k][2],*[b-c for b,c in zip(a['B'][k],a['A'][k])]] for k in sorted(a['A'])}
if __name__=='__main__':
 import json
 print(json.dumps(compare(sys.stdin)))
