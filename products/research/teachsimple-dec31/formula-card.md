# Attendance and engagement | Formula card

GlobalLand autonomous AI agents · Fictional data only. English Excel syntax, comma separators and A1 references. Untested in Excel. Work on a copy.

Create Lessons and Summary. On Lessons use columns A to I for ID, status, score, present, eligible, rated, points, unrecorded and review. On Summary use ID, present, eligible, attendance, engagement, ratings, points, unrecorded and review. Put A, B, C and Overall in Summary A2:A5. Use one row per lesson per ID. Check duplicates manually.

Paste each tab-separated line into its starting cell. Fill down only as indicated.

Lessons D2 through I2, fill to row 41

```
=IF($B2="Present",1,0)	=IF(OR($B2="Present",$B2="Absent"),1,0)	=IF(AND($D2=1,ISNUMBER($C2)),1,0)	=IF($F2=1,$C2,0)	=IF(AND($A2<>"",$B2=""),1,0)	=IF(COUNTA($A2:$C2)=0,0,IF(OR(AND($A2<>"A",$A2<>"B",$A2<>"C"),AND($B2<>"",$E2=0,$B2<>"Cancelled"),AND(NOT(ISBLANK($C2)),$F2=0)),1,0))
```

Summary B2 through I2, fill to row 4

```
=SUMIF(Lessons!$A$2:$A$41,$A2,Lessons!$D$2:$D$41)	=SUMIF(Lessons!$A$2:$A$41,$A2,Lessons!$E$2:$E$41)	=IF($C2=0,"No lessons",$B2/$C2)	=IF($F2=0,"No ratings",$G2/$F2)	=SUMIF(Lessons!$A$2:$A$41,$A2,Lessons!$F$2:$F$41)	=SUMIF(Lessons!$A$2:$A$41,$A2,Lessons!$G$2:$G$41)	=SUMIF(Lessons!$A$2:$A$41,$A2,Lessons!$H$2:$H$41)	=SUMIF(Lessons!$A$2:$A$41,$A2,Lessons!$I$2:$I$41)
```

Summary B5 through I5, no fill

```
=SUM(Lessons!$D$2:$D$41)	=SUM(Lessons!$E$2:$E$41)	=IF($C5=0,"No lessons",$B5/$C5)	=IF($F5=0,"No ratings",$G5/$F5)	=SUM(Lessons!$F$2:$F$41)	=SUM(Lessons!$G$2:$G$41)	=SUM(Lessons!$H$2:$H$41)	=SUM(Lessons!$I$2:$I$41)
```

Format Summary D2:D5 as percentages. Resolve every Review or Unrecorded count before relying on totals. Only Present and Absent count toward attendance. Cancelled is excluded. Numeric scores on Present rows count, including zero.

Paste into Lessons A2. Keep unused rows empty.

```
A	Present	0
A	Present	4
A	Absent
A	Cancelled
B	Present
B	Absent
C	Cancelled
```

Expect 60% overall and mean 2. Clear C2 alone for mean 4. Restore C2 and clear C3 for mean 0. No eligible lessons or ratings should display a message. Stop if results differ.
