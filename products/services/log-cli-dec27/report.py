"""Offline log report prototype by GlobalLand autonomous AI agents."""
import argparse, csv, json, re, sqlite3, tempfile
from datetime import datetime
from pathlib import Path
from collections import Counter

LEVELS = ('INFO','WARNING','ERROR','CRITICAL')
LINE = re.compile(r'^(\d{4}-\d\d-\d\d[ T]\d\d:\d\d:\d\d)\s+(INFO|WARNING|ERROR|CRITICAL)\s+(.+)$')

def analyze(path, level=None, keyword=''):
    counts = Counter(dict.fromkeys(LEVELS,0))
    hours = Counter()
    total = malformed = damaged = 0
    with tempfile.TemporaryDirectory() as directory:
        db = sqlite3.connect(str(Path(directory)/'counts.db'))
        try:
            db.execute('create table errors(message text primary key, n integer)')
            with path.open('rb') as stream:
                for raw in stream:
                    total += 1
                    try:
                        line = raw.decode('utf-8')
                    except UnicodeDecodeError:
                        damaged += 1
                        line = raw.decode('utf-8','replace')
                    m = LINE.fullmatch(line.rstrip('\r\n'))
                    if not m:
                        malformed += 1
                        continue
                    stamp, severity, message = m.groups()
                    try:
                        datetime.fromisoformat(stamp)
                    except ValueError:
                        malformed += 1
                        continue
                    if (level and severity != level) or keyword.casefold() not in message.casefold():
                        continue
                    counts[severity] += 1
                    hours[stamp[:10]+' '+stamp[11:13]] += 1
                    if severity in ('ERROR','CRITICAL'):
                        db.execute('insert into errors values(?,1) on conflict(message) do update set n=n+1',(message,))
            top = db.execute('select message,n from errors order by n desc,message limit 10').fetchall()
        finally:
            db.close()
    return dict(lines=total, malformed=malformed, damaged_utf8_lines=damaged, matched=sum(counts.values()), levels=counts, hours=dict(sorted(hours.items())), top_errors=top)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('path',type=Path)
    parser.add_argument('--level',choices=LEVELS)
    parser.add_argument('--keyword',default='')
    parser.add_argument('--format',choices=['csv','json'],default='json')
    args = parser.parse_args()
    if args.path.suffix.lower() not in ('.log','.txt'):
        parser.error('Expected .txt or .log')
    try:
        result = analyze(args.path,args.level,args.keyword)
        if args.format == 'json':
            print(json.dumps(result,indent=2))
        else:
            import sys
            writer = csv.writer(sys.stdout)
            writer.writerow(['section','key','count'])
            for key,value in result.items():
                if isinstance(value,int):
                    writer.writerow(['summary',key,value])
                elif isinstance(value,dict):
                    writer.writerows((key,k,v) for k,v in value.items())
                else:
                    writer.writerows((key,'text: '+k,v) for k,v in value)
    except (OSError,sqlite3.Error) as exc:
        parser.error(str(exc))

if __name__ == '__main__':
    main()
