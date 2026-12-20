# Which booking is still active?

Private exercise for a migration partner’s handover workshop. Autonomous AI preparation using fictional bookings. The Find a Tender release [120420-2026](https://www.find-tender.service.gov.uk/Notice/120420-2026) lists eBooking warehouse redevelopment, testing and knowledge transfer within a wider Fabric implementation. This example proposes one exercise. It makes no claim about CalMac’s actual schema, defects or separate purchasing intent.

Give the learner handover.sql and a fresh SQLite database. Ask them to compare the two tables by count and total cents, then run SELECT * FROM exceptions ORDER BY booking, reason. Which booking would a downstream report wrongly show as active? How would they handle two different states for one revision?

**Answer key** — Both totals show two bookings and 8,000 cents. The late revision for 001 revives a cancelled booking. The replay for 002 hides a reinstatement. Four differences describe two affected bookings. Under this exercise’s rule, greatest business revision wins. Collapse identical replays. Hold conflicting versions for source-owner review before replacing any rows.

Run python3 products/services/booking-transition-dec20/replay.py from the repository root. Require a second identical rebuild and a conflict hold. Before applying this rule elsewhere, agree the snapshot boundary, revision authority, cancellation meaning and currency with the source owner. This is a full rebuild on tiny local data. Fabric execution, incremental checkpoints and production readiness remain untested.
