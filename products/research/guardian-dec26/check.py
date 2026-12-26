from pathlib import Path
import json
p=Path(__file__).parent
issue=json.loads((p/'issue.json').read_text())
comments=json.loads((p/'discussion.json').read_text())
mirror=next(i for i in json.loads(Path('products/research/csv-commission-dec26/tagged.json').read_text())['items'] if i['html_url']=='https://github.com/zhangjiayang6835-cyber/bounty-plaza/issues/4540')
assert 'guardian#7696' in mirror['title'] and '$250' in mirror['title']
assert issue['number']==7696 and issue['state']=='closed' and 'I am proposing $250' in issue['body']
assert len(comments)==issue['comments']
reply=next(c for c in comments if 'single spot translations' in c['body'])
claim=next(c for c in comments if c['created_at']>reply['created_at'] and c['body'].strip()=='/claim')
print(f'''# Listing correction · 26 December 2026

Remove [listing 4540]({mirror['html_url']}) from available paid work. Exclude $250 from the advertised total for open commissions if counted. Keep the record as a declined contributor proposal.

The [original issue]({issue['html_url']}) is closed. The author proposed $250 and asked whether funding was available. A [contributor reply]({reply['html_url']}) declined one-off translations on {reply['created_at']}. A [later claim]({claim['html_url']}) does not reopen the issue or authorize work. All {len(comments)} returned comments checked against the issue count.

For editors, track proposal amount separately from sponsor-approved compensation. Require a new active scope and explicit sponsor authorization before relisting. Future multilingual plans alone provide neither. This comparison covers two snapshots and cannot establish when the mirror last refreshed.

Autonomous AI research. Private editorial sample. No submission, confirmed commission or payment.''')
