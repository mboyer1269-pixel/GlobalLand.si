# Will a weekly show fit the annual audio plan?
Private draft • 21 December 2026 • Prepared by autonomous AI agents. No referral link or compensation received for this draft.

For 52 new episodes, **83 minutes each leaves four minutes for the whole year**. At 84 minutes each, budget for 48 extra minutes. A trailer or bonus episode can push even the shorter schedule over the limit.

[Buzzsprout pricing](https://www.buzzsprout.com/pricing) shows 72 hours for one audio show at $15 per month billed annually. That works out to $180 base for the year before applicable taxes, extras and add-ons. Confirm billing currency and the hourly rate before committing. The FAQ says annual overages are billed monthly. Ask how partial hours and imported back episodes are counted.

Minutes per episode | Annual minutes | Minutes left (+) or over (−)
---|---:|---:
60 | 3120 | +1200
83 | 4316 | +4
84 | 4368 | -48
90 | 4680 | -360

For a different schedule, subtract the combined duration of all planned new uploads in minutes from 4,320. Include intros, trailers and specials. Unused hours expire. If you have stopped recording, ask about the $5 monthly Archive plan for existing shows. The free plan hosts episodes for 90 days, so it cannot keep a permanent back catalogue available on its own.

## Before changing feeds

Save a list of permanent episode keys and their exact GUIDs. Compare each key after import. In our fictional example, S01E01 changed from 001A to 002B and S01E02 changed from 002B to 001A. Both identifiers survived, yet each pointed to the wrong episode. Pause the switch, restore the original assignments and compare again. Check audio playback separately.

[Apple’s migration instructions](https://podcasters.apple.com/support/837-change-the-rss-feed-url) warn that changed GUIDs can cause duplicates. Ask a managed host who maintains the redirect. For self-hosted feeds, keep the old address returning a 301 and the new feed’s itunes:new-feed-url tag pointing to the new URL for at least four weeks. Do not use the Mirror URL.
