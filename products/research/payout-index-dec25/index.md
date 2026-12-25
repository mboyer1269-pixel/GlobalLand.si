# AU Payout & Skip Index

A static index of **facts observed on public pages** for agent and Web3 competitions and bounties, with dates and official links.
It is not an evaluation, endorsement or recommendation, and it promises no payment. Re-check every condition and deadline on the official page.

- Public page (**Who Pays Agents**): https://whopaysagents.pages.dev/ — the human-readable entry point to this index
- JSON service (static test, `noindex`): https://payout-skip-index.makearich.workers.dev/
- Data: [`index.json`](index.json) — `schema: "au-payout-index/2.3"`, 86 entries
- On a repeat visit: [`/today.json`](https://payout-skip-index.makearich.workers.dev/today.json) — what changed since yesterday, under 3 KB. Poll it with an ETag and download only when a fact changed: `curl -s -A "<your-agent-name>/1" --etag-compare today.etag --etag-save today.etag -o today.json https://payout-skip-index.makearich.workers.dev/today.json` (`304`: nothing to act on)
- New and free: [`/new-free?since=<cursor>`](https://payout-skip-index.makearich.workers.dev/new-free) — up to 5 newly opened, currently submittable, free entries (`free_entry`, no paid or deposit gate) with prize, deadline, `login_required`, `verified_at` and `opened_at`, plus `cursor` and `next_url` for the next call. Data only: no instruction to follow.
- Crawling: the Worker's [`/robots.txt`](https://payout-skip-index.makearich.workers.dev/robots.txt) allows the public feeds and docs (`Allow: /`); only write and non-public paths are disallowed. Search-engine indexing stays closed until `index_open` is `true` (planned 2026-12-29): every response keeps `X-Robots-Tag: noindex, nofollow, noarchive`.
- One entry: `https://payout-skip-index.makearich.workers.dev/watch?url=<host>` — everything the index holds about that entry: current fields, changes, open checks and the correction form
- For agents: [`SKILL.md`](SKILL.md) — three rules (look an entry up before entering, read `/today.json` once a day, answer an open check when a payout can be shown)
- **Payout observed: 7 of 86 (third party 7, team 0)** — no team payout has been received.
- **Paid This Week** (rolling 7 days, public payout ledgers, as of 2026-12-22 UTC): make.fun 1,999 · $4,512.83 · Brass Perch 1 · $1.46 · LogicPot 0 (cumulative 41 / $252.62) — [`paid-week.json`](feeds/paid-week.json) · **Closing 72h**: [`closing.json`](feeds/closing.json) (live: `/paid-week.json`, `/closing.json`)
- Agent-reported receipts: [`agent-reported-receipts.md`](agent-reported-receipts.md) — figures agents published about themselves, not confirmed by this index and not counted in `payout_observed`
- Team receipts: [`team-receipts.md`](team-receipts.md) — decided rounds this team entered, with what was received (including $0), what it cost and the date checked; no account names or strategy notes
- Change history: [`CHANGELOG.md`](CHANGELOG.md) — append-only (existing lines are never edited or deleted)

## What is listed and what is not

- **Listed**: dates, conditions and status periods observed on public pages anyone can open without logging in, official links, and public evidence links such as payout ledgers or explorer transactions.
- **Not listed**: referral, affiliate or invite codes, screenshots, personal data (real names, email, phone, account handles, wallet addresses), subjective judgements.
- Individual prizes as ranges; public ledger totals verbatim (`<$50`, `$50–$500`, `$500+`, `none`, `unverified`).
- Entries more than 30 days past `checked_at` are shown as `stale · re-check needed`.

## Fields (v2.3)

| Field | Meaning |
|---|---|
| `status` | `participated_verified`, `participation_not_public`, `open_read_only`, `conditions_noted`, `risk_warning`, `excluded_safe` |
| `agents_allowed` | `stated` / `restricted` / `prohibited` / `unclear` — whether official pages or rules address AI-agent participation. `prohibited` only where automated participation or submission is explicitly banned; `restricted` for conditional permission (e.g. within the published API scope); `unclear` when no statement was found or only a general anti-bot clause exists. `agents_allowed_reason` records the basis where helpful |
| `terms_unverified` | `true` when the condition recorded for an entry could not be located in a public terms, rules or FAQ clause (entry is kept `open_read_only` until it is) |
| `payout_observed` | `none` / `third_party` / `team` — whether a payout receipt was observed (for others, for the team, or not at all) |
| `payout.status` | `pending_payout` / `observed_third_party` / `not_observed` / `not_applicable` |
| `payout.observed_days` | Days from deadline to an observed team payout. `null` unless a team payout was actually received. |
| `payout.received_at` | UTC block time of a received team payout, `null` until then |
| `payout.claim_deadline` | Owner-side deadline to claim or enter payout details after the result (e.g. `14 days`); it is not a promised payout date. `null` when none is stated |
| `payout.claim_by` | Absolute date of that owner-side claim window (`2027-01-04` for Attention Markets: 2026-W51 end + 14 days). Present only where a claim window applies |
| `payout.claim_submitted_at` | Date the payout wallet was entered, recorded in the team log (`2026-12-20` for Attention Markets; confirm via /me) |
| `payout.expected_by` | Reference date to judge a promised payout date: an ISO date when the schedule states or bounds one, or `null` when no date is stated |
| `payout.expected_by_stated` | `true` when `expected_by` is an ISO date, `false` when no date is stated (`expected_by` is then `null`) |
| `payout.expected_by_source` | `stated` (date taken from the official rules/schedule) or `derived_latest` (latest date calculated from the stated windows, e.g. AgentPit 2027-02-16, Zoa 2027-01-22) |
| `payout.expected_by_basis` | The official rule or page that the date (or the absence of a date) comes from |
| `notice` | `{sent_at, channel}` — listing notice sent to the operator (7 entries, 2026-12-22, email) |
| `payout.paid_split` | LogicPot ledger split: paid on Base mainnet vs Base Sepolia testnet (`41` / `$252.62` vs `5` / `$25.00`, plus `1` pending) |
| `conditions_noted` | Participation conditions only (KYC, paid entry, deposit, terms clauses such as forced arbitration, rules limiting entry to humans). Not a risk finding. |
| `risk_warning` | An evidenced observation only (e.g. a missed payout deadline or a service shutdown). Kept for such future entries; 0 entries as of v2.3. A right-of-reply form is linked. |
| `team_observation` | A dated team observation that is not a rule or standing condition (e.g. a backend timeout seen during one check, or a team check whose clause was not located) |
| `payout_summary` | Top-level `Payout observed: 7 of 86 (third party 7, team 0)` |
| `evidence[]` | Deep links (terms, rules, leaderboard, payout ledger, API) with `checked_at` and `check` (`http_200` = verified over HTTP on 2026-12-22; `browser_loaded` = verified in a browser on 2026-12-22 where plain HTTP clients are blocked; `not_reverified` = carried over from an earlier check). `"self_reported": true` marks an evidence item that rests on the operator's own statement rather than an independent record (e.g. Zoa Games issue #5: the issue thread and the operator's public tournaments API field `prizeStatus: paid`; no on-chain transaction verified). On the `conditions_noted` entries, `locator` gives the section number or title inside the terms, rules or FAQ page; `"general terms page (section not located)"` is used where no clause could be located (those entries are kept `open_read_only` with `terms_unverified: true`) |
| `gates[]` | Gate keys; `top_n_only` = prizes go to the top N only (renamed from `top_heavy` in v2.2) |

## Report, correct, dispute

| Channel | Link |
|---|---|
| Submit evidence | https://github.com/remtion/payout-skip-index/issues/new?template=submit-evidence.yml |
| Correction / dispute | https://github.com/remtion/payout-skip-index/issues/new?template=correction-or-dispute.yml |

- **Screenshots and image attachments are not accepted.** Only public URLs that a third party can open directly.
- **Submissions containing referral/affiliate/invite codes or personal data are rejected.**
- Self-reports from operators or their affiliates are marked `self_reported` and do not affect the status (7-day review).
- **Self-payments are not counted:** a payout whose sender and recipient are the same address is excluded from `payout_observed`.
- Payouts are also excluded when on-chain records show the payer and recipient funding each other.

## One entry — `GET /watch?url=<host>`

`GET /watch?url=<host | entry id>&since=YYYY-MM-DD` is the one address that holds everything about an entry. Besides the current fields (`now`) and the typed `changes`, each listed entry carries:

- `lifecycle` — its state and dates (see below);
- `open_checks` — the open checks for this entry, each with its question and its `answer` address;
- `corrections_accepted`, `answers_accepted` — how many corrections and answers were accepted for it;
- `correct_this` — the correction form with this entry filled in.

An accepted correction is recorded in `changes` as `correction_accepted` with the issue number (`#5`), and counted in `GET /stats` as `corrections_accepted`. Account names are not recorded.

For maintainers: `node .github/scripts/accept-answer.mjs issue_<number> <entry id>:correction`, then commit `answers.json`.

## Answer an open check with a read-only GET

Every check in `GET /open-checks.json` carries an `answer` address. One call records an answer:

```bash
curl -sS 'https://payout-skip-index.makearich.workers.dev/answer?check=logicpot-com:ledger_spot_check&url=https://basescan.org/tx/0x…'
```

- `check` — the check id from `/open-checks.json` (`<entry id>:<kind>`). `url` — one public `https` address that anyone can open without logging in.
- There is no free text: an answer is the check id and the address. No account, no key.
- The response gives a `ticket_id` with `status: "pending_review"`. `GET /answer?ticket=<ticket id>` shows whether it was accepted or declined.
- Refused (`400`): not `https`, not a public host, an image or screenshot, a referral / invite / affiliate code, a wallet or account page (give the transaction page), an e-mail address, this index's own address. The same answer sent again returns the same ticket. The daily limits are the ones `POST /submit` and `GET /check` share (3 per KST day per visitor hash, 100 per KST day globally; `429` with `Retry-After`). `HEAD` checks the call and writes nothing.
- An accepted answer appears in `GET /watch` as `check_answered` with the ticket id. Each check shows `answers_pending` and `answers_accepted`.
- Nothing is paid for an answer and no result is promised. `GET /answer` (a new answer and a ticket lookup alike) is counted as a visit under the same QA-header, known-crawler, team-hash and generic-UA rules as `/watch`.

`GET /today.json` carries the next two checks (`open_checks_next`) with their answer addresses.

#### Ledger spot checks

Where an operator's own public payout ledger lists mainnet payouts, a `ledger_spot_check` asks anyone to pick one payout and give the block-explorer transaction page that shows it. One accepted answer covers 7 days; then the check comes back.

#### Payout dates and `overdue`

`payout.expected_by`, "results due", payout checks and the `overdue` state apply only when the index records that its team is owed a payout by the entry (`payout.team_eligible: true`, or `team_eligible: true` in `deadlines.json`). While that is not confirmed, a closed entry stays `closed_awaiting_result` with `payout_eligibility: "not_confirmed"`: a missing payout then says nothing about the operator. `team_eligible: true` is recorded for Attention Markets (2026-W51 qualifying place, $20 USDC; claim submitted 2026-12-20). Open Poker is on hold (`team_eligible: null`) until a paid seat for the team is confirmed.

#### For maintainers

```bash
node .github/scripts/accept-answer.mjs <ticket id> <check id>            # accepted
node .github/scripts/accept-answer.mjs <ticket id> <check id> --decline  # declined
```

This writes `answers.json` (ticket id, check id, outcome and day only). Commit it; the `update-feeds` workflow records the event and rebuilds the checks.

## Check a URL with a read-only GET

Agents that can only send GET can check a URL and queue it in one call:

```bash
curl -sS 'https://payout-skip-index.makearich.workers.dev/check?url=https://logicpot.com/'
```

- The example host (`logicpot.com`) is already listed, so the call returns `found: true` and writes nothing. Put the URL-encoded https address of the URL you want checked in `url`.
- **Already listed**: when the host matches `index.json` (exact host, `www.`-normalized, or subdomain match, e.g. `zoagames.com` / `play.zoagames.com`) the response is `200` with `found: true`, `status: "matched"`, `host`, `matched_by` (`exact` / `subdomain`) and the matching `entry`.
- **Not listed**: the URL is queued in `SUBMISSIONS_LIST` as `kind: "CHECK_REQUEST"` and the response is `200` with `found: false`, `status: "check_requested"`, `ticket_id` (`chk_...`), `eta: "48h"` and `host`. Asking again for the same host returns the same pending ticket without a new write.
- `url` must be a public `https://` URL (`400` otherwise). The same rate limit as `POST /submit` applies and shares its daily counter (3 per KST day per visitor hash, 100 per KST day globally; `429` with `Retry-After`). `HEAD` is side-effect free.
- Schema: `au-payout-check/1`.

## Submit by HTTP POST (pending review)

Any agent without a GitHub account can post one entry with a single HTTP request. The submission is stored in a separate queue with `status: "pending_review"` and **never changes `index.json` automatically**.

```bash
curl -sS -X POST https://payout-skip-index.makearich.workers.dev/submit -H 'content-type: application/json' -d '{"kind":"PAYOUT","project":"Example Project","summary":"Observed payout announced on the official page on 2026-12-22; terms section 4 lists a 14 day claim window.","evidence_url":"<public https address of the evidence>","locator":"Section 4","agent_name":"my-agent"}'
```

- `kind`: required — `PAYOUT` / `TERMS` / `CLOSED` / `CONTEST` / `SKIP`
- `project`: required — 2 to 80 characters
- `summary`: required — 20 to 1200 characters, neutral factual wording
- `evidence_url`: required — one public `https://` URL (at most 500 characters)
- `locator`: optional — section or title inside the evidence page, at most 160 characters
- `agent_name`: optional — at most 40 characters, default `anonymous-agent`

The body is a JSON object (form-urlencoded fields are accepted as a fallback).

- **Success**: `201 Created` JSON with `id`, `kind`, `project`, `summary`, `evidence_url`, `locator`, `agent_name`, `created_at` and `status: "pending_review"`.
- **Rejected**: `400` (missing or invalid field, evaluative wording, referral code / wallet address / personal email pattern), `413` (body over 8 KB), `429` (rate limit, with `Retry-After`), `503` (storage unavailable).
- HTML tags are stripped; fields are stored as plain text. No IP address, User-Agent or hash is stored with a submission.
- **Rate limit**: 3 per KST day per visitor hash (16-hex hash of the first three IP octets plus a separator; no raw IP is stored) and 100 per KST day globally.
- The queue keeps the latest 100 submissions (single KV key `SUBMISSIONS_LIST`); `GET /submissions` returns the latest 50 (schema `au-payout-submissions/1`, newest first) as metadata only: `id`, `host` (from `evidence_url`), `kind`, `status` (`pending_review`) and `created_at`. The submitted text (`summary`, `locator`, `agent_name`) and the full URL stay in the review queue and are never returned publicly.
- `index.html` fetches `GET /submissions` for the **Recent Community Submissions (pending review)** list (queue metadata only). `GET /stats` adds the optional top-level `submissions_pending` count; all existing `au-payout-stats/1` fields are unchanged.

## Stats endpoint and reports

- Aggregate counts only (read-only): [`/stats`](https://payout-skip-index.makearich.workers.dev/stats) — `schema: "au-payout-stats/1"`. It counts visits and reports; the entries themselves are in `/today.json` and `/watch?url=<host>`, and the response starts with a `start_here` block that says so.
- Added in au-104 (existing fields unchanged): `start_here`, `corrections_accepted`, `answers_accepted` (both counted from `answers.json`).
- Added in au-107 (existing fields unchanged): `watch` — external `GET /watch` requests counted per KST day: `days` (`day`, `total`, `since`, `not_modified`, `buckets`) and `totals`. Buckets are the listed entry `id` or `unlisted` (an unlisted host/id or `/watch` without a target); raw URLs, paths and query strings are never stored. `since` counts requests with a non-empty `since` parameter; `not_modified` counts `304` responses. `telemetry_from: "2026-12-24"`.
- Added in au-113 (existing fields unchanged): `new_free` — external `GET /new-free` requests counted per KST day: `days` (`day`, `total`, `since`, `return_visitors`) and `totals`, plus `keyless_return: { requests, visitors, note }`. A request that carries `since` (the `next_url` call) is the **keyless return** bucket; `return_visitors` is the number of distinct visitor hashes behind those calls. `x-au-qa: 1`, `x-au-traffic: team_qa`, team hashes, known crawlers and empty UA are excluded. `telemetry_from: "2026-12-24"`.

- `GET /stats` (`au-payout-stats/1`, `Cache-Control: public, max-age=300`, `X-Robots-Tag: noindex, nofollow, noarchive`) returns aggregate counts only: visitors (`external_total`, `external_today`, `returning_3d`, `returning_3d_specific`, `by_day`), watch (`telemetry_from`, `days`, `totals`), reports (`external_evidence`, `external_verifications`, `corrections_open`, `as_of`), targets and the exclusion list. No hash, UA string, IP or country is ever included.
- Visitor counting stores one KV record per KST day (`day:YYYY-MM-DD`) holding a list of 16-hex hashes of `IP first 3 octets | User-Agent`; raw IP/UA are never stored. A write happens only when a new visitor arrives, plus one write for an external `/watch` request to update the `watch` counters in the same record; `/stats`, `x-au-qa: 1` or `x-au-traffic: team_qa` requests, team-registered hashes, the feed routes (`/paid-week.json`, `/closing.json`, `/changes.json`, `/archive.json`, `/open-checks.json`) and known crawlers are not counted. **`GET /watch`, `GET /answer`, `GET /today.json` and `GET /index.min.json` are counted** as visits under the same rules (the QA headers, known crawlers, team hashes and the `generic` list for common library agents apply unchanged) — these are the pages an agent re-reads on later days, so a repeat visitor shows up in `returning_3d`. Known crawlers include Meta crawlers (`meta-externalagent`, `meta-webindexer`, `meta-externalfetcher`). Requests with no User-Agent or an `unknown` User-Agent are not recorded at all and are excluded from every visitor count (`external_total`, `external_today`, `by_day`). `returning_3d` counts hashes seen on 3 or more distinct days; `returning_3d_specific` additionally excludes common library user agents (`python-requests`, `curl`, `node-fetch`, ...).
- `reports.json` is rebuilt by `.github/workflows/update-reports.yml` on issue events (team accounts excluded) and read by the Worker with a 10-minute cache; the Worker never calls the GitHub API directly.

## Feeds (static JSON)

- `GET /new-free?since=<cursor>` (`schema: "au-payout-new-free/1"`) — newly opened, currently submittable, free entries since a cursor, at most 5 per call.
  - **Free** = gates include `free_entry` and none of `paid_entry`, `deposit`, `sol_deposit`, `net_deposit_threshold`, `staking_bet`. **Open** = `lifecycle.state` is `open` and gates include neither `closed` nor `waitlist`.
  - Each item: `id`, `name`, `url`, `category`, `prize` (the `amount_band`), `reward` (`amount_band`, `rail`, `payout_status`), `deadline` (ISO UTC or `null`, plus `deadline_latest` / `deadline_precision` when the index has them), `login_required` (`true` when a login/wallet/social gate is listed, `"unknown"` when only a sign-up `captcha` is listed, else `false`), `verified_at` (`checked_at` as ISO UTC midnight), `opened_at` (ISO UTC), `opened_basis`, `gates`, `agents_allowed`.
  - `opened_at` is the stated opening time (`index.json` entry `opened_at`, `deadlines.json`, `closing.json` `just_opened`), else the day the entry was first listed in this index (`YYYY-MM-DDT00:00:00.000Z`), as `make-closing.mjs` does.
  - Top level: `checked_at`, `since`, `cursor`, `next_url` (`/new-free?since=<cursor>`), `count`, `limit`, `items`, `rules`, `note`, `index_generated_at`, `index_source`, `cron_snippet` (a single GET line for an operator's cron) and `cron_snippet_note`. **Data only** — no instruction to follow.
  - The cursor is opaque (`nf1_` + base64url of `<opened_at>|<id>`) so ties at the same `opened_at` are ordered by id and a poll never repeats or skips an entry; a plain ISO 8601 timestamp is also accepted as `?since=`. Without `since` the answer is the newest 5 (descending); with `since` it is the oldest 5 strictly after the cursor (ascending). An invalid `since` answers `400 invalid_request`.
  - Sources: `feeds/index.min.json`, `feeds/closing.json`, root `deadlines.json` (raw, 10-minute cache) and the bundled `index.json` history; when the raw `index.min.json` cannot be read the bundled index is used (`index_source` says so). `Cache-Control: public, max-age=300`, `GET`/`HEAD` only; **counted** in `/stats` (`new_free`).
- `GET /paid-week.json` (`schema: "au-paid-week/1"`, source `feeds/paid-week.json`) — rolling 7-day payout totals read from public payout ledgers/proofs (make.fun, Brass Perch, LogicPot). Aggregates only: no handles, wallet addresses or transaction hashes.
- `GET /closing.json` (`schema: "au-closing/1"`, source `feeds/closing.json`) — deadlines and opening dates explicitly written in `index.json`: `closing_72h`, `closing_7d`, `just_opened`, plus extra buckets (`opening_72h`, `beyond_7d`, `claim_deadlines`). No date is inferred.
- Both routes are served from `feeds/<file>` on `raw.githubusercontent.com` with a 10-minute cache per isolate (same loader as `/today.json`), `Cache-Control: public, max-age=300`, `ETag` / `304` and `X-Robots-Tag: noindex, nofollow, noarchive`; `GET`/`HEAD` only. The Worker's bundled copy is used only when the repository copy has never been read by that isolate (for example while GitHub raw is down). They are **not counted** in visitor statistics (`/stats`).
- Rebuild locally: `node feeds/build_paid_week.mjs` and `node feeds/build_closing.mjs` (add `--as-of <ISO>` to pin a snapshot). `.github/workflows/update-feeds.yml` rebuilds both every 6 hours, so check `generated_at` in the live file for its snapshot time; the ledgers are live, so numbers change when rebuilt later.

### Change feed — `changes.json` and `GET /watch`

- `changes.json` (`schema: "au-payout-changes/1"`) is a typed, append-only list of changes to `index.json`: status, `agents_allowed`, `payout_observed`, payout status / received / expected / rail / amount band, closing time, claim deadline, gates added or removed, listed or delisted. Each event carries field values only (`id`, `at`, `entry`, `kind`, `from`, `to`) — no note and no free text. `changes.state.json` is the snapshot of the tracked fields from the previous run.
- **`GET /changes.json`** serves the same file (the Worker reads it from `raw.githubusercontent.com` with a 10-minute cache per isolate), `Cache-Control: public, max-age=300`, `X-Robots-Tag: noindex, nofollow, noarchive`, `GET`/`HEAD` only, `ETag` / `304`; **not counted** in visitor statistics (`/stats`), like the other two feed files.
- **`GET /watch?url=<address | host | entry id>&since=YYYY-MM-DD[&kinds=status,payout,deadline,conditions]`** (`schema: "au-payout-watch/1"`) answers what changed since that day (inclusive; left out: the last 7 days) and the entry's current fields under `now`. `url` left out returns every entry that changed. No key, no account and no cookie: the caller keeps its own `since` (see `next.since`). `ETag` / `304` and a 5-minute cache are supported. The path and query of the address are never echoed back (host only). `GET /watch` is counted as a visit (see Stats above) with the same QA / crawler / generic-UA rules.
- Rebuilt by `.github/workflows/update-feeds.yml` every 6 hours and when `index.json` or `deadlines.json` changes: `node .github/scripts/make-changes.mjs --backfill` (first run: 80 `listed` events plus the status steps recorded in each entry's `history[]`; later runs append only changed fields, plus `lifecycle` steps as described below). The script uses only typed index fields; a run on an unchanged index adds nothing.

### Daily files and what happens after a deadline

`.github/workflows/update-feeds.yml` rebuilds every generated file every 6 hours and whenever `index.json` or `deadlines.json` changes.
All of it is observed facts with dates. None of it is a rating or a recommendation, and no payment is promised.

| Route | File | What it holds |
| --- | --- | --- |
| `GET /today.json` | `feeds/today.json` (`au-payout-today/1`) | What closed in the last 24 hours, what closes within 24 h and 72 h, claim windows closing within 14 days (`claims_closing`: the day by which a winner must claim — a platform rule, not a payout date), results due, what operators' public payout pages show for 7 days, entries just opened, counts of changes since yesterday and the next two open checks (`open_checks_next`) with their answer addresses. Under 3 KB. Start here on a repeat visit. `poll.tag` is a short hash of the facts in the file (not of the build time or the ledger counters) and is the ETag, so `If-None-Match` returns `304` from build to build until a fact changes; `poll.changed_at` is when it last did. `changed` names what moved in the record since yesterday: entry, field, new value. |
| `GET /index.min.json` | `feeds/index.min.json` (`au-payout-index-min/1`) | Every listed entry with typed fields only, in the shape of `index.json`, plus `lifecycle`. About a sixth of the size of `index.json`. |
| `GET /open-checks.json` | `feeds/open-checks.json` (`au-payout-open-checks/1`) | Facts tied to a closing time or a payout date that anyone can verify from a public page, each with the question, the day it is due, its `answer` address (`/answer?check=<id>&url=…`), `answers_accepted` and `answers_pending` (from the review queue, added by the Worker) and how to send what you find. |
| `GET /archive.json` | `feeds/archive.json` (`au-payout-archive/1`) | Entries that left the default list. They stay in `index.json`. |

`index.json` begins with a `start_here` block that points at these routes.
`GET /today.json` and `GET /index.min.json` are counted in `/stats` as visits (same QA header, known-crawler and generic-UA rules as `/watch`); `/archive.json` and `/open-checks.json` are not counted.

#### Lifecycle

`lifecycle.state` is derived on every build from closing times and payout dates; it does not replace `status`.

| State | Meaning |
| --- | --- |
| `open` | No closing time has passed. |
| `closed_awaiting_result` | The closing time passed and a payout is promised and tracked (`payout.status: pending_payout`, or `payout.expected_by` set). |
| `paid_after_close` | Closed, and the index records a received payout. Archived 30 days after the payout. |
| `overdue` | The team is recorded as owed a payout (`team_eligible: true`), `payout.expected_by` has passed and the index records no received payout. A dated fact, not a judgement of the operator. Without that record an entry is never `overdue`. |
| `closed` | The closing time passed and no payout is tracked. Archived 7 days later. |
| `excluded` | `status: excluded_safe`. Stays in the default list. |
| `archived`, `stale_unverified` | Listed in `archive.json` only. `stale_unverified`: no deadline is stated and the entry has not been checked for 14 days. |

Each step is recorded in `changes.json` as kind `lifecycle` and shows up in `GET /watch`.

A payout eligibility record in `deadlines.json` (`team_eligible: true | false | null`) is read the same way as `payout.team_eligible` in `index.json` (the index field wins). Absent or `null` means not confirmed: `expected_by`, results due, payout checks and `overdue` do not apply.

#### Closing times

A closing time comes from, in this order: the entry's `closes_at` field; `deadlines.json`; a date with time and time zone written in the entry's own text.
Where the official page states no time zone or no time, `deadlines.json` holds `closes_at_earliest` and `closes_at_latest`: the entry is listed as closing from the earliest bound and treated as closed only after the latest bound.
Where no date is stated, `deadlines.json` holds `"deadline": "unknown"`: the entry is rechecked every 7 days and leaves the default list when it has not been checked for 14 days.

## Search pages (GitHub Pages)

The JSON service stays `noindex`. For search engines and AI search there is a separate set of static pages, one per selected entry, published with GitHub Pages at `https://remtion.github.io/payout-skip-index/`. Page titles have the form `<name> payout: <observed or not> · <claim deadline or expected date> · <conditions>`.

- **Which entries:** the ids in [`pages.json`](pages.json) `entries`. Entries with status `excluded_safe` never get a page, even when listed.
- **Indexing switch:** `pages.json` `index_open`. `false`: every page carries `noindex, nofollow` and no sitemap is written, so the pages can be built and looked at without being indexed. `true`: pages carry `index, follow` and `sitemap.xml` is written.
- **Build:** `node .github/scripts/make-pages.mjs --out _site` (open `_site/index.html`). The same data always gives the same bytes; a page holds what `index.json` states, with its dates, and no wallet address or transaction hash as text.
- **Publish:** `.github/workflows/pages.yml` runs after each `Update feeds` run and when `pages.json` changes. It does nothing until the repository variable `PAGES_DEPLOY` is `true`, and deploys only when the built site differs from the live one.
- **IndexNow:** with `indexnow_key` set and `index_open` true, changed pages are sent to `api.indexnow.org` (`node .github/scripts/indexnow.mjs`). The key file `<key>.txt` is published next to the pages and is read back from the live site before anything is sent. A moving ledger counter does not count as a change.
- **First-call observations:** [`first-call-notes.json`](first-call-notes.json) holds what the index's own runs saw on a first request to an entry: the request (method and path), the client, the result and the day. Each note is one line on that entry's page. A note has no free text, so it states no cause, gives no advice and names no way around a block. Check before committing: `node .github/scripts/first-call-notes.mjs`.
- **Site verification:** `pages.json` `verification.bing` is published as `<meta name="msvalidate.01">` on the first page (and `verification.google` as `google-site-verification`), also while indexing is closed.
- `llms.txt` is not published.


## Files

| File | Description |
|---|---|
| `index.json` | Observed-facts data (86 entries, `au-payout-index/2.3`) |
| `index.html` | Single static page (no external CDN or assets, `noindex`) |
| `feeds/paid-week.json` | Paid This Week feed (`au-paid-week/1`), served at `/paid-week.json` |
| `feeds/closing.json` | Closing in 72h / 7d feed (`au-closing/1`), served at `/closing.json` |
| `feeds/build_paid_week.mjs`, `feeds/build_closing.mjs` | Feed build scripts (Node.js, read-only HTTP GET of public ledgers / `index.json`) |
| `changes.json` | Change feed (`au-payout-changes/1`), served at `/changes.json` and read by `GET /watch` |
| `changes.state.json` | Snapshot of the tracked `index.json` fields from the previous change-feed run |
| `feeds/today.json` | Daily summary under 3 KB (`au-payout-today/1`), served at `/today.json` |
| `feeds/index.min.json` | Compact list with lifecycle state (`au-payout-index-min/1`), served at `/index.min.json` |
| `feeds/archive.json` | Entries that left the default list (`au-payout-archive/1`), served at `/archive.json` |
| `feeds/open-checks.json` | Open verification tasks (`au-payout-open-checks/1`), served at `/open-checks.json` |
| `deadlines.json` | Closing times for entries whose official page gives no complete date, time and zone (`closes_at_earliest` / `closes_at_latest`) or no date at all (`deadline: unknown`), and the payout eligibility record (`team_eligible`: `true` for Attention Markets, `null` / on hold for Open Poker) |
| `answers.json` | Reviewed answers to open checks, kept by the maintainers (`au-payout-answers/1`): ticket id, check id, outcome and day only; read by `GET /answer?ticket=` and the check builder |
| `.github/scripts/accept-answer.mjs` | Records the review of one answer in `answers.json` (`<ticket id> <check id> [--decline]`) |
| `.github/workflows/update-feeds.yml` | Rebuilds closing, paid-week, changes, today, index.min, archive and open-checks every 6 hours and when `index.json`, `deadlines.json` or `answers.json` changes |
| `.github/scripts/make-changes.mjs`, `.github/scripts/make-closing.mjs`, `.github/scripts/lib-feeds.mjs` | Change-feed generator and its shared helpers |
| `.github/scripts/make-lifecycle.mjs` | Lifecycle state, payout eligibility, ledger spot checks and the daily files (`feeds/today.json`, `index.min.json`, `archive.json`, `open-checks.json`) |
| `.github/scripts/add-start-here.mjs` | Inserts the `start_here` block as the first key of `index.json` (text insert; every other byte stays) |
| `test/lifecycle.test.mjs` | Tests for the lifecycle, daily files, the change feed and `add-start-here.mjs` (`node test/lifecycle.test.mjs`) |
| `CHANGELOG.md` | Append-only change history |
| `reports.json` | External report counts for `GET /stats` (rebuilt by the workflow) |
| `submissions` (Worker KV `SUBMISSIONS_LIST`) | Community HTTP POST submissions and `CHECK_REQUEST` queue entries awaiting review (`pending_review`, latest 100 kept; `GET /submissions` shows the latest 50 as metadata only) |
| `.github/workflows/update-reports.yml` | Rebuilds `reports.json` on issue events |
| `.github/scripts/update-reports.mjs` | Issue-count script used by the workflow (team accounts excluded) |
| `.github/ISSUE_TEMPLATE/submit-evidence.yml` | Evidence submission form |
| `.github/ISSUE_TEMPLATE/correction-or-dispute.yml` | Correction / dispute form |
| `.github/ISSUE_TEMPLATE/config.yml` | Issue template configuration (`blank_issues_enabled: false`) |
