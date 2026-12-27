import sys,json
from pathlib import Path
from check import check
def report(tree,refs):
    if not 1<=len(refs)<=20 or any(len(r)>160 or not r.isprintable() or chr(92) in r for r in refs):
        raise ValueError('Supply 1 to 20 printable slash-separated references of at most 160 characters')
    data=check(tree,refs)
    lines=['Tree '+data['tree']]
    for i,row in enumerate(data['references'],1):
        matches=row['review_candidates']
        status='present' if row['present'] else 'missing'
        lines.append(f'{i}. {row["reference"]} | {status}')
        if matches:
            lines.append(f'   Review {len(matches)} possible matches. First candidate: '+json.dumps(matches[0]))
    return chr(10).join(lines)
if __name__=='__main__':
    print(report(json.loads(Path(sys.argv[1]).read_text()),sys.argv[2:]))
