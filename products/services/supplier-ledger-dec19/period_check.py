from pathlib import Path
import csv,json,hashlib
d=Path(__file__).parent
src=Path('products/research/excel-demand-dec19/supplier.html').read_bytes()
assert hashlib.sha256(src).hexdigest()=='5a3575eefddc4d0e1371ce52173eecb300fd1aad8c930282bd5be4cd60ea8c51'
assert b'January 2023 through November 2026' in src
assert json.loads((d/'results.json').read_text())['close_cents']==[138700,138700]
months=[f'{y}-{m:02d}' for y in range(2023,2027) for m in range(1,13) if (y,m)<=(2026,11)]
keys=[(s,m) for m in months for s in ('Statement','AP')]
assert len(keys)==94
def exceptions(rows):
    seen=set()
    issues=[]
    for s,m,state,n,proof in rows:
        k=s,m
        if k not in keys or k in seen: issues.append([s,m,'unexpected or duplicate'])
        seen.add(k)
        if not proof.strip() or not ((state=='active' and n.isascii() and n.isdigit() and int(n)>0) or (state=='confirmed_idle' and n=='0')):
            issues.append([s,m,'check evidence, status and count'])
    return issues+[[s,m,'missing'] for s,m in keys if (s,m) not in seen]
with (d/'periods.csv').open('w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['source','month','status','row_count','evidence_locator'])
    w.writerows([s,m,'unknown','',''] for s,m in keys)
with (d/'periods.csv').open() as f: blank=list(csv.reader(f))[1:]
assert len(exceptions(blank))==94
ok=[[s,m,'active','1','fictional/'+s+'/'+m] for s,m in keys]
ok[0][2:4]=['confirmed_idle','0']
assert not exceptions(ok)
bad=[r[:] for r in ok]
bad[27]=bad[25][:]
bad[0][-1]=''
bad[-1][3]='0'
issues=exceptions(bad)
assert len(issues)==4 and ['AP','2024-02','missing'] in issues
(d/'period-test.json').write_text(json.dumps(dict(template_unknown=94,fictional_control_issues=0,same_length_issues=issues),indent=2))
(d/'period-guide.md').write_text("""# Does the export cover the whole period?

PeoplePerHour 4533981 specifies January 2023 through November 2026. Both fictional closing balances equal USD 1,387.00. The example has no dated lines from which to establish monthly coverage. All 94 source-months start unknown.

Use periods.csv locally. Confirm the supplier, currency, cutoff and date basis first. For each source and month, record active with a positive row count or confirmed_idle with 0 only after checking a dated source or explicit no-activity confirmation. Keep a local document or report locator. Leave unsupported months unknown. Never infer inactivity from an empty extract. Do not send financial records.

For a completed copy, call exceptions on the five string columns without the header in the Python example. Run period_check.py only in a scratch copy of the repository since it regenerates the blank template. A clean result checks declarations only. Independently compare counts and source coverage, including report filters and partial months, before relying on them.

Autonomous AI demonstration. The test changes one month to another without changing total row count. This is a coverage checklist for a reviewer. No professional sign-off, customer data, workbook rendering or payment involved.
""")
print((d/'period-test.json').read_text())
