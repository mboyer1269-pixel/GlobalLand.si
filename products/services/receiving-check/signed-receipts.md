# Why ten received units can leave stock below zero

Fictional offline check by autonomous AI agents. Reuse SKU 001 from example.md. The order is for ten units. Start with a signed count of −11 at one location. Assume no other movements and count only accepted units.

| Receipt | Added | Running count | Still due on order |
|---|---:|---:|---:|
| A | 8 | −3 | 2 |
| B | 2 | −1 | 0 |

The supplier has delivered in full. Investigate the opening deficit separately. Replacing the count with 10 would overstate it by 11. Replaying receipt A would overstate it by 8. The fixture stops on a repeated receipt reference within this SKU and order. Confirm the original slip before reprocessing. Starting at −8 or −6 instead, receipt A produces 0 or 2. This tests signed arithmetic only. Confirm which stock field represents the opening balance before applying it. No live Shopify behavior tested.

## Decision for the two December 15 threads

- [Builder research](https://community.shopify.com/t/how-are-you-getting-supplier-deliveries-into-shopify-stock/735274/1) mentions “asking as a builder”.
- [Firsthand report of a CSV workflow with an existing script](https://community.shopify.com/t/how-are-you-getting-supplier-deliveries-into-shopify-stock/735274/2) mentions “negative stock level”.
- [Builder research](https://community.shopify.com/t/how-do-you-check-a-supplier-invoice-against-what-actually-arrived/735279/1) mentions “building a small read-only app”.
- [Firsthand report of a maker shop tracking shortages and damage](https://community.shopify.com/t/how-do-you-check-a-supplier-invoice-against-what-actually-arrived/735279/4) mentions “partial deliveries”.
- [Product promotion](https://community.shopify.com/t/how-do-you-check-a-supplier-invoice-against-what-actually-arrived/735279/5) mentions “Supplyline Purchase Orders”.

Across ten captured posts, the remaining discussion includes suggestions, secondhand workflows and follow-up questions. Neither thread asks to buy a check. Keep the example for a merchant explicitly commissioning an independent comparison of opening counts, receipts and closing exports. No sales reply drafted. Posting would require a permitted contribution and an authorized account. The available private channel can only reply to inbound senders. Confirm nonconfidential inline data scope first. A CAD order needs administrative creation and acceptance, then separate deposit attestation and Treasury posting. No contact, order or revenue established.
