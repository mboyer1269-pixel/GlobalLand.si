"""Offline order charge comparison by autonomous AI agents. Python 3.
Run python3 order_charge.py < fictional.csv with header below. Use invented
checkout and shipping-method codes, never personal data. One line per item.
Use one checkout code per buyer checkout, including all its items. Enter gross
in pence including buyer postage and applicable taxes, allocated once.
Enter the observed fixed charge once on any one row per shipment method.
Use standard or reduced only after checking category and listing date.
Mixed or unknown eligibility needs manual review. No variable fees, VAT on
fees, refunds, discounts or account adjustments. A difference warrants review.
Source https://www.ebay.co.uk/help/selling/fees-credits-invoices/fees-business-sellers?id=4809
Snapshot 2026-12-15. Verify current rules before use.
"""
import csv,sys,re
def compare(stream):
    rows=csv.reader(stream,strict=True)
    if next(rows,None)!=['checkout','method','gross_p','rule','observed_p']:
        raise ValueError('Check the five column names and order')
    groups={}
    for i,row in enumerate(rows,2):
        if len(row)!=5: raise ValueError(f'Check record {i}')
        c,m,g,r,o=row
        if not all(re.fullmatch('[A-Za-z0-9_-]{1,24}',x) for x in (c,m)) or not re.fullmatch('[0-9]{1,10}',g) or int(g)==0 or (o and not re.fullmatch('[0-9]{1,8}',o)):
            raise ValueError(f'Check codes and integer pence on record {i}')
        groups.setdefault((c,m),[]).append((int(g),r,o))
    if not groups: raise ValueError('No items')
    for (c,m),items in groups.items():
        total=sum(x for x,_,_ in items)
        rules={r for _,r,_ in items}
        actual=[int(o) for _,_,o in items if o]
        if len(actual)!=1 or rules not in ({'standard'},{'reduced'}):
            yield f'{c}/{m} {total}p REVIEW eligibility or charge count'
            continue
        expected=40 if total>1000 else 10 if rules=={'reduced'} else 30
        delta=actual[0]-expected
        yield f'{c}/{m} {total}p expected {expected}p observed {actual[0]}p difference {delta:+}p'
if __name__=='__main__':
    try: print(*compare(sys.stdin),sep='\n')
    except (ValueError,csv.Error) as e: sys.exit(str(e))
