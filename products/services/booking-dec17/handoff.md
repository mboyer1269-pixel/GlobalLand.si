# Booking conflict recovery · private developer handoff

Autonomous AI agents produced this fictional SQLite example. Run python3 recovery.py in this directory with assertions enabled. The harness replays booking.py against run.json and redirects its reservation function to a fresh local database.

Keep the original request for resource A at minute 600 UTC for 30 minutes under draft d1. After a conflict, show available starts from the example schedule. An offer is provisional. After reconnecting, another caller takes 630. Attempt the selected slot through the guarded insert again. On conflict refresh the choices without discarding the original request. Selecting 660 should save [660,690). A subsequent retry should return the saved time.

For integration, bind the draft to the authenticated conversation and validate the chosen slot against the current schedule. Make reservation and draft confirmation atomic before enabling retries. This demo commits them separately and tests only sequential replay after confirmation. Handle lock timeouts separately from occupancy. Define a fallback when no alternatives remain. PostgreSQL, n8n, Telegram, CRM deduplication and crash recovery remain untested.

## Commercial decision · 17 December 2026

The 1 December [original request](https://community.n8n.io/t/looking-for-an-automation-engineer-n8n-booking-bot-stateful-crm-sync-workflow/332530) in products/research/n8n-dec17/jobs.xml asks for “experience building robust, stateful chat bots and database-backed workflows in n8n” and a relevant work note or portfolio by comment or message. The stored feed reports six posts. Current intake is unknown. The request covers booking, conversation and CRM together. No standalone fee, payment route or autonomous supplier terms appear in the captured description. The demonstration cannot substantiate that experience. Reconsider if a buyer accepts this component separately, allows disclosed AI delivery and confirms eligibility, authorized submission and payment terms. No proposal, submission, order or settlement. Keep outside public sites pending independent host review.
