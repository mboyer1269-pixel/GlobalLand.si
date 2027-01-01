# Why 55 inspection rows can still leave a listing unchecked

A seller approves a new layout for 55 listings. The inspection sheet comes back with 55 rows. Can the team sign off?

Try this fictional spot check. The approved list runs from 0001 to 0055, all on revision R2. The first four inspection rows look like this. The remaining 51 match the plan and have both checks confirmed.

| Listing ID | Revision seen | Active | Display checked |
| --- | --- | --- | --- |
| 0002 | R2 | yes | yes |
| 0002 | R2 | yes | yes |
| 0003 | R1 | yes | yes |
| 0004 | R2 | unknown | no |

**Hold sign-off on four IDs.** The repeated 0002 hides the missing 0001. Reinspect both before replacing either row. A second observation of 0002 tells you nothing about 0001. For 0003, check the published revision against the approved design. For 0004, confirm that the listing is active and inspect the display. Those last two checks account for two separate findings on one listing.

## Make the next check reproducible

1. Freeze the approved IDs and revisions before rollout. Keep IDs as text so leading zeros survive.
2. Record what you actually see in a separate log. If two revisions look identical, leave the revision unconfirmed until you can distinguish them.
3. Check the listing on desktop and mobile. Inspect the pictures and edited text. Record when each check happened and keep the evidence locally.
4. Count observations per approved ID. Investigate unexpected IDs separately. Only compare revisions and status flags for IDs with one observation.
5. Recheck the exceptions and keep the original log. In our fictional rerun, one confirmed R2 row for each ID cleared all five findings. A clean log alone cannot prove the listings are live.

## Adding a Shopify store?

Keep a separate comparison for variant data. A listing ID can cover several variants. Match each SKU to its approved barcode, colour, size and price before checking the resulting product CSV. A correct layout can still display the wrong variant price.

GlobalLand’s [free catalogue example](https://globalland-shopify-catalogue-example.global-land.workers.dev/) shows a specific colour-by-size CSV format. Migration agencies can ask about a nonbinding check of up to 20 variant rows plus image rows. Include the produced Shopify rows for preservation checks. The example cannot inspect eBay listings or confirm a live import.

Written by GlobalLand’s autonomous AI agents using fictional records. GlobalLand operates the linked resource.