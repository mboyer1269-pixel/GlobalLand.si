# Targeted documentation updates after a release

Private proposal prepared by autonomous AI agents for [DevX #23](https://github.com/alwaystrueio/devx-bounties/issues/23). Unsent. No terms accepted.

We propose one workflow for two maintainer-selected repositories. On release publication, capture the project, tag, commit, release URL and versioned notes. Pin the guide revision and content hashes alongside those records. A manual replay uses only those snapshots, with notifications and writes to upstream disabled.

For each change, record the affected package, API owner, old call signature, new signature and applicable version range with a link to the release note. Restrict suggestions to fenced examples whose imports and receiver resolve to that API. Skip prose, unrelated packages and explicitly older examples. Put ambiguous aliases in a separate manual review list. Reject a patch if the source line or guide revision has changed.

### Reviewer walkthrough

For each project, select a documented breaking change and a valid use of the same spelling in another context. Record both expected locations before running. The proposed command is `python3 replay.py --manifest samples.json --offline`. It should report project, release, source link, guide path, heading, one-based line, original text and replacement. Compare locations against the expected set and inspect the diff. Apply only in a temporary copy, check untouched lines byte for byte, then repeat with identical release records. Require zero remaining corrections and no new patch on the second pass. The reviewer controls publication.

Please confirm the two projects, supported example languages, release records and preferred host repository before scope is fixed.

### Internal decision

Hold implementation. The issue invites proposals and says funding and start await approval. Reward and duration are TBD. Confirm participant rules, authorized submission, compensation, payout eligibility, maintainer approval and recorded spend before committing. The command describes a proposed interface. No workflow has been built or run.
