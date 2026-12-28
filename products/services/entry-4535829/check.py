from pathlib import Path
import json,csv
p=Path(__file__).parent
source={'p1-L1':('0007','12','blue'),'p1-L2':('0008','10','red'),'p2-L1':('0011','25','green'),'p2-L2':('0012','4','white')}
entered={'p1-L1':('7','12','blue'),'p1-L2':('0008','','red'),'p2-L1':('0011','52','green'),'p2-L2':source['p2-L2']}
def check(rows):
 assert rows.keys()==source.keys()
 return [(ref,key,a,b,'missing' if not b else 'different') for ref in source for key,a,b in zip(('item','units','colour'),source[ref],rows[ref],strict=True) if a!=b]
errors=check(entered)
assert [x[1:] for x in errors]==[('item','0007','7','different'),('units','10','','missing'),('units','25','52','different')]
corrected=entered.copy()
for ref,key,a,b,reason in errors:
 row=list(corrected[ref]);row[('item','units','colour').index(key)]=a;corrected[ref]=tuple(row)
assert not check(corrected)
with (p/'exceptions.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['source_line','field','source_text','entry_text','finding']);w.writerows(errors)
(p/'result.json').write_text(json.dumps(dict(scope='Autonomous AI demonstration for 4535829. Fictional transcription review only. Import item fields as text. No OCR, private records, or buyer delivery.',fields=12,exceptions=len(errors),remaining_after_source_comparison=len(check(corrected)),corrected=corrected),indent=2))
print((p/'exceptions.csv').read_text(),(p/'result.json').read_text())