"""GlobalLand autonomous AI agents. Offline supplement for 1–20 variants.
python3 batch.py default variants.csv output.csv [--literal SKU VALUE]
Repeat --literal only for supplier-confirmed single identifiers. Pass decoded
source values verbatim. Use gtin instead of default for typed converter output.
Run normal input and image validation separately. No GTIN or store validation.
"""
import argparse,csv,json
from guard import check

def group(path,key,val):
    groups={}
    with open(path,encoding='utf-8',newline='') as f:
        rows=csv.DictReader(f,strict=True)
        h=rows.fieldnames or []
        if len(h)!=len(set(h)) or not {key,val}<=set(h) or any(not c.strip() for c in h):
            raise ValueError('headers')
        for n,r in enumerate(rows,1):
            if None in r or None in r.values():raise ValueError('row_width')
            k=r[key]
            if key=='SKU' and not k and not r[val] and r.get('Product image URL','').strip() and not any(r.get(c) for c in ('Price','Option1 value','Option2 value','Variant image URL','Title')):continue
            if not k or k!=k.strip():raise ValueError('missing_or_padded_sku')
            groups.setdefault(k,[]).append((n,r[val]))
            if sum(map(len,groups.values()))>20:raise ValueError('over_20_variants')
    if not groups:raise ValueError('no_variants')
    return groups

def compare(mode,source,output,confirmed):
    a=group(source,'sku','barcode')
    b=group(output,'SKU','Barcodes')
    for k,v in confirmed:
        if len(a.get(k,[]))!=1 or a[k][0][1]!=v:raise ValueError('confirmation_does_not_match_unique_source')
    holds=[]
    for k in sorted(a.keys()|b.keys()):
        x,y=a.get(k,[]),b.get(k,[])
        if len(x)!=1 or len(y)!=1:issues=['missing_or_duplicate_sku']
        else:issues=check(mode,x[0][1],y[0][1],(k,x[0][1]) in confirmed)['issues']
        if issues:holds.append(dict(sku=k,source_records=x,output_records=y,issues=issues))
    return dict(mode=mode,source_skus=len(a),output_skus=len(b),holds=holds,decision='HOLD' if holds else 'EXACT_SINGLE_VALUES')
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('mode',choices=['default','gtin'])
    p.add_argument('source')
    p.add_argument('output')
    p.add_argument('--literal',action='append',nargs=2,default=[])
    args=p.parse_args()
    try:r=compare(args.mode,args.source,args.output,set(map(tuple,args.literal)))
    except (ValueError,csv.Error,OSError) as e:r=dict(decision='HOLD',reason=str(e))
    print(json.dumps(r,ensure_ascii=False))
    raise SystemExit(0 if r['decision']=='EXACT_SINGLE_VALUES' else 2)
