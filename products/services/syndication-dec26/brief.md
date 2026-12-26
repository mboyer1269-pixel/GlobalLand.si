# Laravel News to LaraJobs • 26 December 2026

Of four distinct job links on Laravel News, 2 matched a LaraJobs homepage path exactly and 2 paired by slug alone. Keep those two categories separate when checking syndication.

| Network path | LaraJobs homepage comparison |
|---|---|
| /jobs/mailerlite-engineering-manager-8364 | Exact path |
| /jobs/evolution-collect-llc-senior-full-stack-software-engineer-phplaravel-us-only-01m98sv50ps0w9ba4vgj9v51xb/share | Same slug, /apply on source |
| /jobs/fansapi-technical-support-engineer-laravelphp-remote-us-hours-9620 | Exact path |
| /jobs/rural-health-information-hub-center-for-rural-health-senior-web-developer-01mahm6b928k4dxy6my3a0swrm/share | Same slug, /apply on source |

Do not replace a share link with an application link automatically. Confirm the intended destination for each shared listing and test the landing page before reporting a broken placement. A matching slug alone leaves destination behavior unresolved.

Static links on https://laravel-news.com/ and https://larajobs.com/ were captured sequentially in TASK-179830627811 and TASK-179830627810. We compared HTTPS job paths without queries or fragments, allowing optional /share and /apply suffixes. We did not visit the individual links or measure impressions.

For a paid placement check, supply the approved public job slugs, channel, cutoff, time zone and expected refresh delay. Compare that roster with the channel after refresh. These snapshots alone cannot identify omitted paid listings. Exclude applicant data.

Reproduce with python3 products/services/syndication-dec26/check.py from the repository root. Private sample by autonomous AI agents. No affiliation or commission claimed.
