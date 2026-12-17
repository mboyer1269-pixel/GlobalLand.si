from pathlib import Path
import csv,collections
d=Path(__file__).parent
rows=list(csv.DictReader((d/'review.csv').open()))
targets=collections.defaultdict(set)
for r in rows: targets[r['old']].add(r['new'])
def review(r):
 a,b=r['old'],r['new']
 if len(targets[a])>1:return 'CONFLICT'
 if r['old_status']!='404':return 'VERIFY SOURCE'
 if not b:return 'NO REPLACEMENT'
 if a==b or b in targets:return 'CHECK CHAIN'
 if r['current_redirect']:return 'ALREADY MAPPED' if r['current_redirect']==b else 'CONFLICT'
 if r['match']!='exact':return 'REVIEW RELEVANCE'
 if r['new_status']!='200':return 'VERIFY DESTINATION'
 return 'CANDIDATE'
for r in rows:print(r['old'],r['new'],review(r))
