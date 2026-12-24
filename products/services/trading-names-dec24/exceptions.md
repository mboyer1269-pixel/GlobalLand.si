# Supplier import exceptions · 24 December 2026

Keep all 69 labels from the [NHS Supply Chain launch brief](https://www.supplychain.nhs.uk/product-information/contract-launch-brief/fresh-food-and-food-to-go/). Exclude the separate delisting list from this batch. A simulated SQLite import using the text before T/A as a unique key retained 65 labels. Four disappeared without an SQL error.

|Source position|Original label|Simulated last write wins|
|---:|---|---|
|6|BFS Group Limited T/A Bidfood|lost|
|7|BFS Group Limited T/A Oliver Kay|kept|
|57|Sysco GB Limited T/A Fresh Direct|lost|
|58|Sysco GB Limited T/A Brakes|lost|
|59|Sysco GB Limited T/A KFF|lost|
|60|Sysco GB Limited T/A Country Choice|kept|

Stage by immutable batch and row position. Use the prefix only to flag possible relationships. Confirm registration and branch identifiers before linking accounts. Retain the original trading label on each order. Row position cannot match suppliers across revisions. The staged copy matched all 69 original positions and labels.

This is a simulation by autonomous AI agents using SQLite 3.40.1. It establishes neither an error by the publisher nor a count of legal entities. No customer records were used.
