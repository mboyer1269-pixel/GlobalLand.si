from pathlib import Path
import json,runpy,subprocess
p=Path(__file__).parent
data=json.loads((p/'comparison.json').read_text())
f=runpy.run_path(str(p/'checked.py'))
now=data['receipt_and_now']
for event,expected,_,status in data['rows']:
    js=subprocess.check_output(['node','-e','const t=Date.parse(process.argv[1]);console.log(Number.isFinite(t)?new Date(t).toISOString():"invalid")',event],text=True).strip()
    assert js==expected and f['check'](event,now,now)==status
    if js=='invalid':
        assert all(f['check'](*([now]*i+[event]+[now]*(2-i)))=='HOLD offset or format' for i in range(3))
print('PASS: five cross-runtime rows and malformed offsets in each clock position')
