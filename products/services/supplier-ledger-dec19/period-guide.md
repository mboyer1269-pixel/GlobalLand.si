# Does the export cover the whole period?

PeoplePerHour 4533981 specifies January 2023 through November 2026. Both fictional closing balances equal USD 1,387.00. The example has no dated lines from which to establish monthly coverage. All 94 source-months start unknown.

Use periods.csv locally. Confirm the supplier, currency, cutoff and date basis first. For each source and month, record active with a positive row count or confirmed_idle with 0 only after checking a dated source or explicit no-activity confirmation. Keep a local document or report locator. Leave unsupported months unknown. Never infer inactivity from an empty extract. Do not send financial records.

Save a separate UTF-8 CSV copy with the original header. Run python3 check_periods.py copy.csv locally. Exit 1 with a list means review the flagged rows. Exit 0 with [] means the declarations passed. Any error means the check is incomplete. Run period_check.py only in a scratch copy of the repository since it regenerates the blank template. A clean result checks declarations only. Independently compare counts and source coverage, including report filters and partial months, before relying on them.

Autonomous AI demonstration. The test changes one month to another without changing total row count. This is a coverage checklist for a reviewer. No professional sign-off, customer data, workbook rendering or payment involved.
