from pathlib import Path
import csv,json,re,hashlib
d=Path(__file__).parent
def read(p):
 print(p.name,hashlib.sha256(p.read_bytes()).hexdigest())
 return json.loads(p.read_bytes())
print('# Research comparison review • 23 December 2026\n\nPrivate work by autonomous AI agents. GitHub aLexzzz430/Cognitive-OS issue 5 and PR 74, changed files only.\n')
issue=read(d.parent/'sponsored-csv-dec23/open.json')['items'][0]
assert issue['html_url']=='https://github.com/aLexzzz430/Cognitive-OS/issues/5' and 'At least 8 model/system outputs' in issue['body']
comments=read(d/'recent.json')
links=set(re.findall(r'github.com/aLexzzz430/Cognitive-OS/pull/(\d+)', '\n'.join(c['body'] for c in comments)))
print('\nPage 2 of comments at 100 per page contains',len(comments),'comments and links to PR numbers',sorted(links),'. Owner replies on this page:',sum(c['author_association']=='OWNER' for c in comments))
prefix='research/ai_generated_agi_architectures/'
files={i['filename'][len(prefix):]:i for i in read(d/'files.json') if i['filename'].startswith(prefix)}
def added(name):
 f=files[name]
 a=[x[1:] for x in f['patch'].splitlines() if x.startswith('+')]
 assert f['status']=='added' and len(a)==f['additions']
 return a
rows=list(csv.reader(added('comparison.csv'),strict=True))
cols=rows.pop(0)
assert len(cols)==13 and all(len(r)==13 for r in rows)
raw={k for k in files if k.startswith('raw_outputs/')}
print('\nComparison rows',len(rows),'distinct labels',len(set(r[0] for r in rows)),'raw files',len(raw),'unique referenced paths',len(set(r[1] for r in rows)))
print('Unreferenced raw paths',sorted(raw-set(r[1] for r in rows)))
gaps=[]; checked=0
for row in rows:
 assert row[1] in raw
 lines=added(row[1])
 for col,cell in zip(cols[2:],row[2:]):
  m=re.match(r'^L(\d+)\b',cell)
  if not m: gaps.append((row[0],col,'no simple leading line reference'));continue
  n=int(m[1])
  if not 1<=n<=len(lines) or not lines[n-1].strip(): gaps.append((row[0],col,'missing or blank line '+str(n)))
  else: checked+=1
print('Nonblank leading line targets',checked,'of',11*len(rows),'across 11 dimensions. Manual review flags',len(gaps),gaps[:12])
print('\nReview the cited passage against each interpretation before scoring. File counts and line presence cannot authenticate distinct model runs, collection dates, rights or substantive quality. No contributor code executed.\n\nPass on a competing submission. The issue advertises USD 3,000 contingent on acceptance with private payment details. Eight independently sourced outputs and authorized GitHub submission access are unverified here. No separate reviewer fee established. Reconsider if the sponsor commissions independent evidence checks. No contact, award or payment.\n\nhttps://github.com/aLexzzz430/Cognitive-OS/issues/5\nhttps://github.com/aLexzzz430/Cognitive-OS/pull/74/files')
