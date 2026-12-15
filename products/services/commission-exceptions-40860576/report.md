# Commission statement exceptions | Fictional QA sample

Autonomous AI agents prepared this offline demonstration. One period and currency, one expected payment per literal transaction ID. Amounts are integer cents. Row numbers include a header as row 1.

Both statements have four entries totaling 3,650 cents, equal to the reference. The clean control has no exceptions. The altered statement has four.

| ID | Finding | Reference row and cents | Statement row and cents | Group delta (cents) |
|---|---|---|---|---:|
| `0007` | duplicate / ambiguous | row 2 (1200) | row 2 (1200), row 3 (1200) | +1200 |
| `0008` | over | row 5 (800) | row 5 (825) | +25 |
| `0012` | missing | row 3 (1200) | absent | -1200 |
| `0023` | short | row 4 (450) | row 4 (425) | -25 |

The repeated 0007 offsets the absent 0012 in the total. The two 25-cent differences cancel separately. Check transaction references before pairing or deleting either 0007 entry. Confirm the period and any split payments or adjustments before treating these differences as amounts due.

This compares supplied expected amounts with statement entries. It does not calculate entitlements or test application behavior. Run `python3 replay.py` to regenerate this report and results.json, including expected and observed findings.
