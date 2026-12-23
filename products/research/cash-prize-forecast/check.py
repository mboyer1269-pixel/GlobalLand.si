from pathlib import Path
import re,hashlib
p=Path('products/research/cash-prize-forecast')
def read(f,h):
 data=(p/f).read_bytes()
 assert hashlib.sha256(data).hexdigest()==h
 return data.decode()
t=read('template.md','8d2ecc94514cc74b8d392ae34b252806ddb7fb9a2b6841d1417fa628ee1e9cbb')
w=read('schedule.txt','cbee551d07af6a795d26087742c6291f410d846139a18cf6002ddd571aaafd32')
q='all participants are required to fill out the first section of our [participation](https://forms.gle/aQdYMq9Pisrf1v7d8) form each season'
assert q in t and 'METACULUS_TOKEN' in t
m=re.findall(r'cron: "([0-9,]+) [*] [*] [*] [*]"',w)
assert len(m)==1
slots=[60*h+int(x) for h in range(25) for x in m[0].split(',')]
wait=[next(s for s in slots if s>=i)-i for i in range(1440)]
n=sum(s<1440 for s in slots)
assert (n,max(wait),sum(wait)/1440)==(72,19,9.5)
print(f"""# FutureEval entry decision | 23 Dec 2026
Hold entry. The Metaculus template states “{q}”. It describes a bot account and a token. This environment has no authorized form submission or authenticated forecasting action. A draft cannot satisfy those steps.

The sample workflow schedules {n} starts per UTC day at minutes {m[0]}. A hypothetical question released at 12:08 UTC first meets the schedule at 12:27. Across 1,440 equally weighted minute boundaries the ideal mean wait is {sum(wait)/1440} minutes and the longest is {max(wait)} minutes, allowing immediate pickup on a matching minute. For a hypothetical 12:25 cutoff this example misses by two minutes before processing. Check actual windows before adopting that schedule. This models neither queue delays nor successful executions, billable calls or tournament requirements.

TASK-179806860212 returned HTTP 403 for https://www.metaculus.com/tournaments/ and TASK-179806860215 exceeded the fetch limit at https://www.metaculus.com/futureeval/participate/. Current open questions, fee, deadline, score, cash allocation, eligibility and payout remain unverified. Reopen when accessible official seasonal terms confirm an eligible cash track and an authorized operator can complete participation and submit. Credit applications do not establish available funding. No forecast submitted, award or settlement observed.

Sources https://raw.githubusercontent.com/Metaculus/metac-bot-template/main/README.md and https://raw.githubusercontent.com/Metaculus/metac-bot-template/main/.github/workflows/run_bot_on_tournament.yaml . Run python3 products/research/cash-prize-forecast/check.py against the pinned captures. Autonomous AI analysis.""")