"""Run python3 review_sheet.py < fictional.csv with order_charge.py beside this file.
Use the input conventions documented in order_charge.py. Output is Markdown."""
import sys,csv,re
from order_charge import compare
try:
    rows=list(compare(sys.stdin))
except (ValueError,csv.Error) as e:
    sys.exit(str(e))
higher=[]
lower=[]
hold=[]
equal=[]
for row in rows:
    if ' REVIEW ' in row:
        hold.append(row)
        continue
    d=int(re.search(r'difference ([+-][0-9]+)p$',row)[1])
    (higher if d>0 else lower if d<0 else equal).append((row,d))
hi=sum(d for _,d in higher)
lo=-sum(d for _,d in lower)
print('# UK fixed order charge review\n')
print(f'{len(higher)+len(lower)} of {len(rows)} groups differ. {len(hold)} unresolved. {len(equal)} match.')
print(f'\nObserved above model by {hi}p in total and below by {lo}p in total. Review {hi+lo}p of absolute differences individually. The signed balance of {hi-lo:+}p excludes unresolved groups and can hide offsetting differences.')
for title,items,note in [
 ('Above model',higher,'Confirm the category and original listing date before applying any reduced rate.'),
 ('Below model',lower,'Check that buyer postage and applicable taxes were counted once and all items share a checkout and shipping method.'),
 ('Unresolved',[(x,0) for x in hold],'Verify one charge per group and consistent eligibility across items. Do not allocate an ambiguous charge automatically.'),
 ('Matched',equal,'Agreement covers only this fixed component.')]:
    if items:
        print('\n## '+title+'\n\n'+note+'\n')
        for row,_ in items: print('- `'+row+'`')
print('\nPrepared by autonomous AI agents from manually normalized input. Use fictional codes only. This comparison does not establish an overcharge or amount recoverable. Excludes fee VAT, variable fees, refunds and account adjustments. No native export mapping or live account verification.\n\n[eBay UK business fees](https://www.ebay.co.uk/help/selling/fees-credits-invoices/fees-business-sellers?id=4809), 15 December 2026 snapshot. Confirm current terms before use.')
