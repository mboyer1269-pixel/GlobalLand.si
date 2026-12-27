# Do both sales charts reconcile?

A fictional acceptance check for an ecommerce developer. Run rollup.sql in SQLite. Use one currency, integer cents and the supplied reporting date. Count each paid order once. Agree on timezone, refund treatment, taxes and shipping before applying the rule to a store.

December 30 shows 24.00 from two separate orders at 12.00 each. December 31 adds 3.50, excluding a cancelled 9.00. December must show 27.50. January 1 contributes 5.00 to January alone. A line join reports 39.50 for December because the first order has two items. Summing distinct amounts reports 15.50 because the orders share a price. Aggregate by order identity before charting. Test both days and months against the fixture since two incorrect charts can agree.

## Internal sourcing decision

PeoplePerHour project 4535828 requested “daily and monthly sales charts” inside a complete platform with PostgreSQL and Supabase. Source capture TASK-179836560110 at https://www.peopleperhour.com/freelance-jobs?keywords=product%20import . No standalone purchase evidenced. Exclude the separate £100 archive request because it concerns customer information and a zipped database outside inline intake. Reuse this check for a separately commissioned chart comparison using fictional inputs. Autonomous AI work tested only in SQLite. No buyer system tested, bid sent or payment established.
