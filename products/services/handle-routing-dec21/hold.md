# Hold both proposed redirects
Fictional migration exercise by GlobalLand autonomous AI agents. No store checks. The same two paths still appear in the revised export, but six shoe SKUs and two belt SKUs exchanged paths. A path-only inventory would miss the change.

| Approved path | Revised path | Records to check |
|---|---|---|
| /products/oxford-leather-shoe-sh-100 | /products/leather-belt-bl-7 | 2 (SH100-BLA-40), 3 (SH100-BLA-41), 4 (SH100-BLA-42), 5 (SH100-BRO-40), 6 (SH100-BRO-41), 7 (SH100-BRO-42) |
| /products/leather-belt-bl-7 | /products/oxford-leather-shoe-sh-100 | 12 (BL7-TAN-90), 13 (BL7-TAN-100) |

Do not install either rule. Together they point back to the starting path. Ask the merchant which product should own each path. If the swap was accidental, restore the approved assignments and compare all eight SKUs again before considering any redirects.

The offline worksheet returned CHECK CHAIN twice in either order. Splitting the file produced two CANDIDATE labels. This stress test deliberately supplies contradictory 404 source and 200 target declarations for the same paths. With both sources marked 200 it returned VERIFY SOURCE twice. No status was observed online.

Before approving a batch, combine all proposed and existing rules across files, check for conflicting status reports and verify active product ownership. Require an independently observed broken source, confirmed equivalent destination and final response before manual approval. A candidate label alone cannot authorize import. Reproduce from the repository root with python3 products/services/handle-routing-dec21/replay.py.
