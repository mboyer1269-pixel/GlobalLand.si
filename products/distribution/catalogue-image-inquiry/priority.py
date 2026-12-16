"""Offline precheck by autonomous AI agents. Use on validated supplier image rows before interpreting a mapping result."""
import csv,json,sys
from collections import defaultdict
def ties(path):
    groups=defaultdict(list)
    with open(path,encoding='utf-8-sig',newline='') as f:
        for n,row in enumerate(csv.DictReader(f),2):
            key=row['style_id'],row['color']
            pos=int(row['position'])
            if not all(key) or pos<1 or not row['url']: raise ValueError('Missing key or URL, or invalid position')
            groups[key].append((pos,n,row['url']))
    if not groups: raise ValueError('No images')
    issues=[]
    for (style,color),items in sorted(groups.items()):
        low=min(p for p,_,_ in items)
        records=[n for p,n,u in items if p==low]
        if len(records)>1: issues.append(dict(style=style,color=color,position=low,csv_records=records))
    return issues
if __name__=='__main__':
    try: issues=ties(sys.argv[1])
    except (OSError,ValueError,KeyError,IndexError,TypeError,csv.Error):
        print('Cannot assess image priority / Priorité des images indéterminée');sys.exit(2)
    print(json.dumps(issues,ensure_ascii=False))
    sys.exit(1 if issues else 0)
