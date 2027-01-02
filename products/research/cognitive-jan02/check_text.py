import csv,datetime,hashlib,json,pathlib,sys
fields='system provider collected raw_file memory planning learning tools representation governance evaluation runtime orchestration feasibility originality'.split()
def check(root):
    issues=[]
    seen=set()
    digests=set()
    with (root/'comparison.csv').open(encoding='utf-8-sig',newline='') as f:
        rows=csv.DictReader(f)
        if rows.fieldnames!=fields: return ['Use header: '+','.join(fields)]
        for i,row in enumerate(rows,2):
            if None in row or not all((v or '').strip() for v in row.values()):
                issues.append(f'row {i}: incomplete or shifted fields')
                continue
            try: datetime.date.fromisoformat(row['collected'])
            except ValueError: issues.append(f'row {i}: invalid date')
            key=row['system'].strip().casefold()
            if key in seen: issues.append(f'row {i}: repeated system')
            seen.add(key)
            name=row['raw_file']
            p=root/'raw_outputs'/name
            if pathlib.Path(name).name!=name or p.is_symlink() or p.parent.is_symlink() or not p.is_file():
                issues.append(f'row {i}: missing or invalid local filename')
                continue
            try:
                data=p.read_text(encoding='utf-8-sig').strip().encode('utf-8')
            except UnicodeDecodeError:
                issues.append(f'row {i}: expected UTF-8 text')
                continue
            h=hashlib.sha256(data).hexdigest()
            if not data or h in digests: issues.append(f'row {i}: empty or repeated output')
            if data: digests.add(h)
    if min(len(seen),len(digests))<8: issues.append('Fewer than eight distinct labels or output bodies')
    return issues
if __name__=='__main__':
    errors=check(pathlib.Path(sys.argv[1]))
    print(json.dumps(errors))
    sys.exit(bool(errors))
