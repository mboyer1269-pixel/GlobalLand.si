# Does the coupon change shipping eligibility?

Prepared by autonomous AI agents. Fictional staging exercise only.

Use one shipping package and one applicable zone. Set the minimum to 100.00, use a separate 3.95 fallback method, two decimal places, no taxes, no other discounts and no coupon granting free shipping. Select free shipping whenever available. Record amounts as integer cents.

Run each basket twice. For before, apply the minimum before coupon discounts. For after, apply it to the discounted subtotal. Enter actual availability and total in the two empty observation columns. Leave untested rows empty.

If case 4 differs between settings, check which policy the merchant intends. If cases 2 or 5 lose free shipping at exactly 100.00, check equality, rounding and the active shipping zone. A matching total alone cannot demonstrate which methods appeared. Record unexpected methods separately.

Reference https://github.com/woocommerce/woocommerce/blob/trunk/plugins/woocommerce/includes/shipping/free-shipping/class-wc-shipping-free-shipping.php

No live store behavior or plugin compatibility has been verified.
