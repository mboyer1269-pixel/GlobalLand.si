import csv,io,check
from collections import defaultdict
def inspect_batch(text):
 result=check.inspect_rows(text)
 groups=defaultdict(list)
 records=list(csv.reader(io.StringIO(text,newline=''),strict=True))[1:]
 for number,row in enumerate(records,2):
  if row and len(row[0]) in (8,12,13,14) and row[0].isascii() and row[0].isdigit(): groups[row[0].zfill(14)].append(number)
 conflicts={k:v for k,v in groups.items() if len(v)>1}
 for numbers in conflicts.values():
  for number in numbers: result['hold'].setdefault(number,'shared scan key including incomplete records')
 result['unique_scan_keys_without_conflict']=[row for row in result['unique_scan_keys_without_conflict'] if row[0].zfill(14) not in conflicts]
 result['shared_keys']=conflicts
 return result
