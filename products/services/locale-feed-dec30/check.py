from pathlib import Path
import json
src=json.loads(Path('products/services/structured-copy-dec30/fragments.json').read_text())
ai='TRAINED_ALGORITHMIC_MEDIA'
base={k:(v['structuredDescription']['content'],ai) for k,v in src.items()}
translations={'001':('Sac Arc en cuir grainé avec poche zippée. Dimensions 28 × 18 × 8 cm.',ai),'002':None}
def select(key,translated):
    value=base[key] if translated is None else translated
    content,origin=value
    if not content.strip() or origin not in (ai,'DEFAULT'): raise ValueError('hold for source review')
    return {'sku':key,'source_language':'en' if translated is None else 'fr','content':content,'digitalSourceType':origin,'hold': 'missing translation' if translated is None else 'merchant review'}
rows=[select(k,translations[k]) for k in base]
assert rows[1]['content']==base['002'][0] and rows[1]['hold']=='missing translation'
assert rows[0]['content']==translations['001'][0]
tests=[]
for original,local in [('DEFAULT',ai),(ai,'DEFAULT')]:
    base['control']=('placeholder',original)
    actual=select('control',('simulation',local))
    assert actual['digitalSourceType']==local and select('control',None)['digitalSourceType']==original
    tests.append(dict(source=original,translation=local,wrong_if_inherited=original!=local))
for bad in [('',ai),('simulation',None)]:
    try: select('001',bad)
    except ValueError: continue
    raise AssertionError
print(json.dumps(dict(worksheet=rows,simulated_labels=tests,invalid_cases_held=2),ensure_ascii=False,indent=2))
