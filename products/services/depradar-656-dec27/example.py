import csv,io,json
records=[dict(issue_ref='example/project#7',amount='12500000000000000001'),dict(issue_ref='example/project#8',amount='0')]
expected=[[r['issue_ref'],r['amount']] for r in records]
def compare(fields):
    stream=io.StringIO(newline='')
    csv.writer(stream).writerows([[r.get(k,'') for k in fields] for r in records])
    stream.seek(0)
    rows=list(csv.reader(stream,strict=True))
    return dict(rows=rows,width_ok=all(len(r)==2 for r in rows),values_ok=rows==expected)
wrong=compare(['title','reward'])
right=compare(['issue_ref','amount'])
assert wrong['width_ok'] and not wrong['values_ok'] and right['values_ok']
print(json.dumps(dict(missing_properties=wrong,requested_properties=right),indent=2))
