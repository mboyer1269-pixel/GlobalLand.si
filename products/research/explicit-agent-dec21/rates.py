from pathlib import Path
from decimal import Decimal as D
import re
p=Path('products/research/explicit-agent-dec21')
s=(p/'policy.md').read_text()
rows=re.findall(r'\| \$(\d+) \| \*\*≈ \$([\d,.]+)\*\*',s)
assert len(rows)==12 and '1.25 × R × 0.72' in s
out=['# Reward table correction proof','Prepared by autonomous AI from https://github.com/zhangjiayang6835-cyber/bounty-plaza/blob/main/REWARD_POLICY.md','Assume the displayed formula, exact decimals and no intermediate rounding. Amounts in USD. Both rates are shown for shared endpoints.','','| Face | Printed | Formula | Assessment |','|---:|---:|---:|---|']
for x,y in rows:
 x=int(x); y=D(y.replace(',',''))
 vals=[D(x)*D('1.25')*D(r)/100*D('0.72') for lo,hi,r in [(25,50,95),(50,200,92),(200,500,90),(500,1000,87),(1000,999999,85)] if lo<=x<=hi]
 status='Mismatch' if y not in vals else 'Specify boundary' if len(vals)>1 else 'Matches'
 out.append(f'| {x} | {y} | '+ ' or '.join(f'{v:.2f}' for v in vals)+' | '+status+' |')
assert any('| 50 | 44.40 | 42.75 or 41.40 | Mismatch' in line for line in out)
out+=['','Editor action — hold the $50 example. Confirm which tier owns each endpoint and when rounding applies. If the lower percentage starts at each threshold, publish $41.40 for $50 and rerun all examples. The table describes estimates only. No actual disbursements were tested.']
f=p/'rate-check.md';f.write_text('\n'.join(out)+'\n');print(f.read_text())