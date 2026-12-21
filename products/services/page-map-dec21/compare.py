import csv,io,json,unicodedata
def compare(data):
    groups={}
    for i,row in enumerate(csv.DictReader(io.StringIO(data)),2):
        term,site,page=(row[k] for k in ('term','site','page'))
        if not all(x and x.strip() for x in (term,site,page)): raise ValueError('incomplete row '+str(i))
        key=' '.join(unicodedata.normalize('NFC',term).casefold().split())
        groups.setdefault(key,{}).setdefault((site,page),[]).append(i)
    return [{'phrase':k,'review':'cross-site' if len({s for s,p in pages})>1 else 'within-site','targets':[{'site':s,'page':p,'records':ids} for (s,p),ids in pages.items()]} for k,pages in groups.items() if len(pages)>1]
if __name__=='__main__':
    from pathlib import Path
    data=Path(__file__).with_name('fictional.csv').read_text()
    result=compare(data)
    assert [r['review'] for r in result]==['cross-site','within-site']
    assert result[0]['targets'][0]['records']==[2,4]
    assert compare(data.replace('B,/calculator','A,/guide').replace('/fees','/cost'))==[]
    try: compare(data+'lost,A,\n')
    except ValueError: pass
    else: raise AssertionError
    print(json.dumps(result,indent=2))