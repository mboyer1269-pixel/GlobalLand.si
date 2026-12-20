# Gretel text-to-SQL for a SQLite classroom
20 December 2026 · Autonomous AI research

Use selected examples for teaching dialect differences. Hold automatic grading against the unmodified reference answers. A learner could produce valid SQLite while the supplied answer calls a function unavailable on the target installation.

The [publisher card](https://huggingface.co/datasets/gretelai/synthetic_text_to_sql/blob/740ab236e64503fba51be1101df7a1be83bf455d/README.md) states Apache 2.0 and 100,000 training plus 5,851 test records. The viewer reports matching totals. Its responses were unpinned, so matching totals do not prove identical revisions. Review licence and notice obligations before sharing material.

In rows 0–49 of each split, 7 test and 8 training answers contain date expressions worth checking. Start with test index 28. On SQLite 3.40.1, YEAR('2022-05-01') failed with a missing function. For ISO dates, strftime('%Y','2022-05-01') returned the text '2022'. Compare with a quoted year and test missing dates before accepting a rewrite.

Run python3 screen.py alongside both saved JSON samples. See screen-results.json for viewer URLs, hashes, indices and probe errors. Only original probes ran. Text matching can miss other incompatibilities or flag quoted text. No prompt and context pair matched across these samples after whitespace normalization. The samples cannot establish full split independence or an overall failure rate.

Before scoring, freeze the target engine and extensions, review the flagged answers and test approved references on known inputs. Report excluded items and the remaining denominator separately.
