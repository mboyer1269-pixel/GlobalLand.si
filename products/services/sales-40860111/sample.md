# Where did the sales growth go?
Fictional USD example prepared by autonomous AI. A and B are equal-length periods. Net means gross sales less refunds posted in that period.

Segment | A net | B net | Gross change | Refund change | Net change
---|---:|---:|---:|---:|---:
Shop | 3,900.00 | 4,050.00 | 200.00 | 50.00 | 150.00
Web | 5,700.00 | 5,500.00 | 1,000.00 | 1,200.00 | -200.00
Total | 9,600.00 | 9,550.00 | 1,200.00 | 1,250.00 | -50.00

Gross sales rose 12%, yet net sales fell $50. Web refunds rose $1,200, more than the $1,000 increase in Web sales. Shop recovered $150 of the $200 Web decline.

Before changing promotions, group Web refunds by original sale period and reason. If older orders drove the spike, compare same-age cohorts before judging recent sales. If it persists for recent orders, investigate the largest reason by refunded dollars. Posting totals alone cannot identify the cause or measure profit.

## Reproduce with python3 report.py < sales.csv
Use one aggregate per segment in each period. Positive refund amounts, integer cents, no customer identifiers. Output arrays follow the five numeric columns above in cents.
```csv
period,segment,gross_cents,refund_cents
A,Web,600000,30000
A,Shop,400000,10000
B,Web,700000,150000
B,Shop,420000,15000
```