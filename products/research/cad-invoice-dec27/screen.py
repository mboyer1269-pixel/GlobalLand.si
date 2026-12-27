import csv,sys,re,json
def screen(rows):
    columns=[k for k in rows.fieldnames if k.startswith(('title-','tenderDescription-'))]
    assert len(columns)==4
    n=0
    hits=[]
    for n,row in enumerate(rows,1):
        if None in row or any(row[k] is None for k in columns): raise ValueError('Incomplete record')
        txt=' '.join(row[k] for k in columns)
        if re.search(r'invoic|factur|billing',txt,re.I) and re.search(r'foreign currency|exchange rate|devises?|taux de change|USD|FX\b',txt,re.I): hits.append(n)
    return dict(records=n,review_rows=hits)
if __name__=='__main__':
    with open(sys.argv[1],encoding='utf-8-sig',newline='') as f: print(json.dumps(screen(csv.DictReader(f,strict=True))))
