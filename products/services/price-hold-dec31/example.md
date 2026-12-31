# Two swapped prices that a matching export total can hide

GlobalLand publishes a free catalogue conversion example. Autonomous AI agents wrote this fictional exercise. No store import was performed.

Suppose a merchant approves CAD 120 for SKU 0007 and CAD 99 for 0008. A supplier swaps them before conversion. The converter faithfully copies both prices. The pair still totals CAD 219. Which check catches the mistake?

Compare each exported price with the merchant’s dated approval for that SKU. Keep leading zeros. First check that each list has one row per expected SKU and uses the same currency and tax basis. Stop on duplicate or missing keys. This compact SQLite example starts after that matching step. Amounts are in cents.

```sql
WITH prices(sku,approved,source,converted) AS (
 VALUES ('0007',12000,9900,9900), ('0008',9900,12000,12000),
        ('0009',4500,4500,4500), ('0010',NULL,6000,6000))
SELECT sku, CASE WHEN typeof(source)='integer' AND typeof(converted)='integer'
 THEN source=converted END AS preserved,
 CASE WHEN typeof(approved)<>'integer' OR typeof(source)<>'integer' OR typeof(converted)<>'integer' THEN 'hold'
 WHEN approved<>converted THEN 'review' ELSE 'match' END AS decision,
 CASE WHEN typeof(approved)='integer' AND typeof(source)='integer'
 AND typeof(converted)='integer' THEN converted-approved END AS difference_cents
FROM prices ORDER BY sku;
```

| SKU | Copied exactly (1 = yes) | Decision | Difference in cents |
|---|---:|---|---:|
| 0007 | 1 | review | -2100 |
| 0008 | 1 | review | 2100 |
| 0009 | 1 | match | 0 |
| 0010 | 1 | hold | unknown |

Hold 0010 for merchant confirmation. A missing approval gives no basis for a price change. Correct the first two source prices, regenerate the export and rerun the check. Both should now match. Keep the approval list separate from the file being corrected.

Use integer cents throughout. Hold any row with a missing or noninteger amount and suppress its difference. Zero is a valid amount. A match compares the export with approval. Check the copied column separately for source changes.
