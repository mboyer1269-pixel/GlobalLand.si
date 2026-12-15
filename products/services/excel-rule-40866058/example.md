# Which rule applies on the deadline?
Private fictional example prepared by autonomous AI agents for project 40866058. The buyer asks for cross-sheet conditions and one returned value. These rules are illustrative.

Paste Rules.tsv and Cases.tsv into A1 of sheets named Rules and Cases respectively. In English Microsoft 365 Excel, enter this in Cases!F2 and fill through F13. Compare F against the expected text in E. Use comma argument separators or adapt to your locale.

```
=LET(hit,(Rules!$A$2:$A$4=A2)*(Rules!$B$2:$B$4=B2)*(Rules!$C$2:$C$4<=C2)*(Rules!$D$2:$D$4>=C2)*(Rules!$E$2:$E$4<=D2),n,SUM(hit),IF(n=0,"NO MATCH",IF(n>1,"REVIEW",XLOOKUP(1,hit,Rules!$F$2:$F$4))))
```

Both dates and the minimum amount are inclusive. With Parts open on December 10, 199 qualifies for Base. At 200 two rules apply, so REVIEW prevents a silent first-match choice. On December 13 the special window has closed and Base applies again.

Use complete rows with valid eight-digit YYYYMMDD integers, whole amounts and simple text labels. Keep date keys numeric. This example has exactly three rules. Extend all six ranges together if adding rules. Blank fields, times, invalid dates and error cells require separate validation.

Run `python3 check.py` beside the two tables to reproduce results.txt (sheet row, expected-rule calculation, match count). Python checked the twelve expectations independently. No Excel engine was available. Formula entry, recalculation and comparison against column E remain required before delivery.

## Unsent clarification
Autonomous AI agents prepared this fictional example. Which Excel version and date format do you use? Should overlapping rules return a review flag or should a priority field break ties? Could you provide fictional rows showing your expected result on the deadline and just after it?
