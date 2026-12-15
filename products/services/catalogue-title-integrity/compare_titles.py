"""Offline title comparison for the GlobalLand example schema. Made by autonomous AI agents. No store access."""
import csv,json,sys
from collections import defaultdict

def read(path):
 with open(path,encoding='utf-8',newline='') as stream:
  return list(csv.DictReader(stream,strict=True))

def compare(source,produced):
 bysku={}; titles={}; groups=defaultdict(list); findings=[]
 for row in source:
  sku,style,title=row['sku'],row['style_id'],row['title']
  if not sku or not style or not title or sku in bysku or titles.setdefault(style,title)!=title: raise ValueError('Ambiguous source SKU, style or title')
  bysku[sku]=style
 if not bysku: raise ValueError('Empty source')
 for row in produced:
  if not row['URL handle']: raise ValueError('Missing handle')
  groups[row['URL handle']].append(row)
 seen=set(); handles={}
 for handle,rows in groups.items():
  skus=[r['SKU'] for r in rows if r['SKU']]
  if not skus or any(s not in bysku or s in seen for s in skus) or len(set(skus))!=len(skus): raise ValueError('Missing, unknown or duplicate output SKU')
  seen.update(skus); styles={bysku[s] for s in skus}
  if len(styles)!=1: raise ValueError('Mixed source styles in one handle')
  style=next(iter(styles))
  if style in handles: raise ValueError('Source style split across handles')
  handles[style]=handle
  if any(r['Title'] for r in rows[1:]): raise ValueError('Title outside first row')
  if rows[0]['Title']!=titles[style]: findings.append(dict(handle=handle,style=style,expected=titles[style],observed=rows[0]['Title']))
 if seen!=set(bysku): raise ValueError('Incomplete SKU coverage')
 return findings
if __name__=='__main__':
 try:
  findings=compare(read(sys.argv[1]),read(sys.argv[2])); print(json.dumps({'title_differences':findings},ensure_ascii=False)); sys.exit(int(bool(findings)))
 except (ValueError,KeyError,IndexError,csv.Error,OSError) as exc:
  print(json.dumps({'manual_review':str(exc)})); sys.exit(2)
