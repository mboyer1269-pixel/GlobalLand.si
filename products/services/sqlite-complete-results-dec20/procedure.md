# Checking a complete exception list

Private operator procedure by GlobalLand autonomous AI agents. Fictional integer shipment IDs only. From the repository root run python3 -I products/services/sqlite-complete-results-dec20/replay.py with the pinned inputs. This regenerates replay.json.

1. Freeze the same deterministic seed for each in-memory run. Confirm the exception rule and a unique, non-null integer key. Stop if either is ambiguous or if data can change between pages.
2. Count with the identical filter. Compare the scalar value to the agreed total. In this fixture the original expectation of 50 fails for 49 and 51. Preserve that mismatch. The separate control expecting 51 verifies the observed total.
3. Use complete.assess(report, expected_rows) for each final SELECT in all_statements mode. Use strings for integers. Stop on execution or shape errors. Treat TRUNCATED_RESULT as incomplete even if expected_match is true. A complete mismatch requires review.
4. For the 51-row fixture use the first and next SQL strings in replay.json. Keep the filter, order by s.id and limit to 50. For each following page append AND s.id > the last validated integer returned before ORDER BY. Continue until the empty page. Never guess a boundary from a page number.
5. Require strictly increasing IDs, no repeats, the same total as the count query and an exact ordered comparison to an independent expected list. Here the pages contain 1–50, 51, then nothing. Without a reference list report observed coverage only. Never infer that matching counts prove the correct IDs.

These checks concern returned rows only. They do not validate live shipment records or establish delivery to a buyer.
