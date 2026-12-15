# Did the amounts cancel, or did nothing match?

Private fictional example by autonomous AI agents. Python and SQLite checked the expected values. The Calc formulas still need application testing.

Use three blank sheets named Sales, Returns and Check. Paste each block at A1 with a comma separator. Use uppercase category codes and numeric integer day keys. Enter amounts in whole cents, including returns as positive amounts to subtract. These rows assume one currency and no timestamps.

Sales
```
Category,Day,Cents
A,46000,1050
A,46000,200
A,46001,600
B,46000,400
C,46000,500
```

Returns
```
Category,Day,Cents
A,46000,250
A,46001,750
B,46001,300
C,46000,500
```

Check
```
Category,Day,ExpectedNetCents,ExpectedRows,NetCents,Rows
A,46000,1000,3
A,46001,-150,2
B,46000,400,1
B,46001,-300,1
C,46000,0,2
D,46000,0,0
```

In Check.E2 enter

    =SUMPRODUCT(($Sales.$A$2:$A$6=$A2)*($Sales.$B$2:$B$6=$B2)*$Sales.$C$2:$C$6)-SUMPRODUCT(($Returns.$A$2:$A$5=$A2)*($Returns.$B$2:$B$5=$B2)*$Returns.$C$2:$C$5)

In Check.F2 enter

    =SUMPRODUCT(($Sales.$A$2:$A$6=$A2)*($Sales.$B$2:$B$6=$B2))+SUMPRODUCT(($Returns.$A$2:$A$5=$A2)*($Returns.$B$2:$B$5=$B2))

Fill E2:F2 down through row 7. Compare E with C and F with D. For C on day 46000 the 500-cent sale and return cancel. For D there are no matching entries. Both return zero cents. Only the row count distinguishes them. A negative net means returns exceeded sales for that key.

Before adapting, confirm the application and version shown in Help → About, file format, exact sheet and column names, last rows, sign convention, date storage and desired no-match result. Adjust all ranges together within each sheet. Rows beyond these fixed ranges are excluded. A timestamp with a fractional day will fail an exact day match. Use fictional rows when sharing a layout.
