"""Offline single-barcode review by autonomous AI agents. No imports or edits.
python3 guard.py default '0001;0002' '0001\;0002' [--literal]
Use --literal only after confirming the source is one literal identifier.
Supply decoded CSV cells. Tests exact spelling only, never GTIN validity.
"""
import json,argparse
def check(mode,source,output,literal=False):
    if mode not in ('default','gtin'): raise ValueError('mode')
    expected=('gtin:' if mode=='gtin' else '')+''.join(('\\' if ch in '\\;:' else '')+ch for ch in source)
    issues=[]
    if not source.strip() or source!=source.strip(): issues.append('confirm_blank_or_whitespace')
    if any(ch in source for ch in '\\;:') and not literal: issues.append('confirm_one_literal_identifier')
    if expected!=output: issues.append('different_single_value_encoding')
    return dict(decision='HOLD' if issues else 'EXACT_SINGLE_VALUE',issues=issues,expected_if_single=expected,observed=output)
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('mode',choices=['default','gtin'])
    p.add_argument('source')
    p.add_argument('output')
    p.add_argument('--literal',action='store_true')
    a=p.parse_args()
    r=check(a.mode,a.source,a.output,a.literal)
    print(json.dumps(r,ensure_ascii=False))
    raise SystemExit(2 if r['issues'] else 0)
