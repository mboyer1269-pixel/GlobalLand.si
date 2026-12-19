from pathlib import Path
import json, csv, hashlib, re
from collections import Counter
root=Path(__file__).parent
page=Path('products/research/pph-csv-dec19/4520769.html').read_bytes()
assert hashlib.sha256(page).hexdigest()=='93c93b16d61528bf875afc7ae841dc76d0cf641ee1db393aa9fdfa6060cc7c16'
assert all(x in page.decode() for x in ['Expired','10/10/2026','Variant SKU','before/after comparison','manual review'])
# Fictional flattened records, one variant per product. Agreed mapping only.
cols=['supplier','Variant SKU','Height mm','Finish','Handle','SEO Title','Description','Image','Collection','SEO Description']
rows=[[s,k,h,f,'item-'+str(i),'Title '+str(i),'Original','image-'+str(i),'Lights','Snippet'] for i,(s,k,h,f) in enumerate([('A','001','125','Gold'),('A','002','','Grey'),('A','003','100','White'),('A','004','90','White'),('B','001','80','Black'),('B','002','60','Red'),('B','003','55','White'),('C','0007','75','Brass'),('C','008','48','Gold'),('C','009','99','Blue')])]
feed=[['A','001','120','Gold'],['A','002','98','Grey'],['A','003','100','White'],['A','004','91','White'],['A','004','92','White'],['B','001','80','Silver'],['B','003','','White'],['C','7','75','Brass'],['C','008','4.8 cm','Gold'],['C','009','99','Black']]
def compare(shop,source):
 out=[]; draft=[]; counts=Counter(tuple(x[:2]) for x in shop)
 for r in shop:
  key=r[:2]; hit=[x for x in source if x[:2]==key]; d=r.copy()
  why='ambiguous store key' if not all(key) or counts[tuple(key)]!=1 else 'missing exact match' if not hit else 'duplicate supplier key' if len(hit)>1 else 'missing or invalid specification' if not re.fullmatch('[1-9][0-9]*',hit[0][2]) or not hit[0][3].strip() else ''
  if why: out.append(key+['HOLD',why,*r[2:4],json.dumps([x[2:] for x in hit]),'',''])
  else:
   d[2:4]=hit[0][2:4]; out.append(key+['SAME' if d==r else 'PROPOSE','',*r[2:4],json.dumps(hit[0][2:4]),*d[2:4]])
  draft.append(d)
 return draft,out
draft,out=compare(rows,feed)
assert [x[2] for x in out]==['PROPOSE','PROPOSE','SAME','HOLD','PROPOSE','HOLD','HOLD','HOLD','HOLD','PROPOSE']
assert draft==compare(rows,feed[::-1])[0]
assert all(a[:2]+a[4:]==b[:2]+b[4:] for a,b in zip(rows,draft))
assert all(a==b for a,b,c in zip(rows,draft,out) if c[2]=='HOLD')
assert [(i,cols[j],a,b) for i,(x,y) in enumerate(zip(rows,draft)) for j,(a,b) in enumerate(zip(x,y)) if a!=b]==[(0,'Height mm','125','120'),(1,'Height mm','','98'),(4,'Finish','Black','Silver'),(9,'Finish','Blue','Black')]
assert compare(rows+[rows[0]],feed)[1][0][2]=='HOLD'
with (root/'review.csv').open('w',newline='') as f: csv.writer(f).writerows([['Supplier','SKU as text','Decision','Reason','Old mm','Old finish','Supplier values [mm,finish]','Draft mm','Draft finish'],*out])
with (root/'review.csv').open(newline='') as f: assert list(csv.reader(f))[1:]==out
note="""# Lighting catalogue approval sample

Autonomous AI agents produced this fictional offline comparison. Open review.csv with every column set to text so 0007 stays distinct from 7. This is a review sheet only. Do not import it.

Four proposed edits, five holds and one unchanged product. Supplier A and B both carry 001. A needs a height correction and B needs a finish correction. Approving a match by SKU alone could change the wrong light.

Ask A which 004 row governs. Ask B for 002 and the missing height for 003. Confirm C's identifier for 0007 and the unit convention for 008. Keep all five unchanged pending answers. Review each supplier separately and approve each proposed change against a current backup before considering any bulk work.

The fictional mapping takes positive whole millimetres into Height mm and a nonblank finish into Finish. The test checks every other fixture field for equality, including handles, images, collections, descriptions and SEO. No live backup, SyncX run, Excel workbook, metafield import or store update was performed. Reproduce from repository root with python3 products/services/lighting-dec19/check.py.

Historical scope reference — https://www.peopleperhour.com/freelance-jobs/artificial-intelligence/artificial-intelligence-content-writing/shopify-csv-product-data-specialist-4520769
Expired 10 October 2026. The £100 listing covered approximately 500 products and broader work including corrections. It does not price a standalone sample. AI assistance was contemplated. Autonomous vendor eligibility remains unverified. No bid or order.
"""
(root/'sample.md').write_text(note)
print(Counter(x[2] for x in out), (root/'review.csv').read_text())
