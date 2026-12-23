# Viewing and exporting Shopify Payments payout details

The [**Payouts**](https://admin.shopify.com/payments/payouts) page of your Shopify admin displays your pending funds, any reserved funds, and your scheduled and previous payouts grouped by payout date. You can review the details and transactions of each payout, and [export a list of your payouts](#export-payouts). You can also export your transactions as a CSV file to view the total fees for each payout and pending transaction, or [export the transactions for a specific payout](#export-a-payout).

To reconcile balance activity across a date range, you can use the [Shopify Payments activity report](https://help.shopify.com/en/manual/payments/shopify-payments/payouts/payouts-activity-report.md) from **Finance** > [**Documents**](https://admin.shopify.com/finance/documents) in your Shopify admin.

## Understanding the Payouts page

The **Payouts** page lists your payouts by payout date. Depending on your store's payout setup, a payout date can include more than one payout. For each payout date, you can review the total amount paid or expected, the individual payouts for that date, and the transactions and adjustments that make up each payout.

If a payout includes transactions, then the payout displays **Transactions from** and the dates of those transactions, such as May 21 to May 22.

The payout date is the date that Shopify sends the payout to your bank. After the payout is sent, it typically takes 1 to 3 business days to arrive, depending on your bank.

The **Payouts** page also includes the following sections:

* **Pending**: Funds that have been captured but not yet added to a scheduled payout, not including reserved funds.
* **Reserve**: Funds that are held in a [reserve](https://help.shopify.com/en/manual/payments/shopify-payments/payouts/reserves.md). This section is displayed only when your account has reserved funds. When a reserve is active, this section might also display [why your funds are held and until when](https://help.shopify.com/en/manual/payments/shopify-payments/payouts/reserves.md#reserve-details).

Pending amounts and payout dates are estimates. The final payout amount can change before funds are sent to your bank account because of refunds, chargebacks, reserves, adjustments, or processing updates.

The details of a payout include the following information:

* Payout status
* Payout ID
* Payout amount
* The bank account where the payout is being sent
* The bank reference number, when available
* A breakdown of charges, refunds, adjustments, fees, reserves, and retried payouts
* Transactions included in the payout

The **Adjustments** amount in a payout's breakdown combines several transaction types. For example, it can include chargebacks, chargeback fees, refund failures, bill payments, Shop Cash activity, Shopify Credit repayments, and transactions with the **Adjustment** type. To learn what makes up the amount, review the payout's transactions and their [transaction types](#transaction-types).

If your store receives payouts in multiple currencies, then payout and transaction details can be separated by currency. To learn more, refer to [payouts in multiple currencies](https://help.shopify.com/en/manual/payments/shopify-payments/store-currency/payouts-in-multiple-currencies.md). If your store has more than one business entity, then you can select a business entity to view only its payouts.

### Transaction types {#transaction-types}

Each transaction on the **Payouts** page has a type that describes the balance activity. Exported CSV files include the type in the <strong translate="no">Type</strong> column, but the type in a CSV file can be less specific than the type on the **Payouts** page. For example, Shopify Capital repayments, chargeback fees, and Shopify Protect credits all use the <code translate="no">adjustment</code> type in a CSV file. To identify one of these transactions, match its date and amount with the transaction on the **Payouts** page.

The following table describes common transaction types:

<div>
<table>
  <caption>Common Shopify Payments transaction types, as they're displayed on the Payouts page and in exported CSV files.</caption>
  <thead>
    <tr>
      <th scope="col"><b>Type on the Payouts page</b></th>
      <th scope="col"><b>Type in CSV files</b></th>
      <th scope="col"><b>Description</b></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td scope="row"><b>Charge</b></td>
      <td><code translate="no">charge</code></td>
      <td>A payment that a customer made for an order.</td>
    </tr>
    <tr>
      <td scope="row"><b>Refund</b></td>
      <td><code translate="no">refund</code></td>
      <td>A refund that you issued to a customer for an order.</td>
    </tr>
    <tr>
      <td scope="row"><b>Refund Failure</b></td>
      <td><code translate="no">refund_failure</code></td>
      <td>A refund that couldn't be completed. The refund amount is returned to your balance.</td>
    </tr>
    <tr>
      <td scope="row"><b>Chargeback</b></td>
      <td><code translate="no">chargeback</code></td>
      <td>A <a href="https://help.shopify.com/en/manual/payments/chargebacks.md">chargeback</a> that a customer opened for an order. The disputed amount is deducted from your balance.</td>
    </tr>
    <tr>
      <td scope="row"><b>Chargeback Won</b></td>
      <td><code translate="no">chargeback won</code></td>
      <td>A chargeback that was resolved in your favor. The disputed amount is returned to your balance.</td>
    </tr>
    <tr>
      <td scope="row"><b>Chargeback Fee</b></td>
      <td><code translate="no">adjustment</code></td>
      <td>A chargeback fee that's recorded as a separate transaction.</td>
    </tr>
    <tr>
      <td scope="row"><b>Shopify Protect Credit</b></td>
      <td><code translate="no">adjustment</code></td>
      <td>A reimbursement from <a href="https://help.shopify.com/en/manual/payments/shop-pay/shopify-protect/addressing-chargebacks.md">Shopify Protect</a> for a fraudulent chargeback on a protected order. If the chargeback is resolved in your favor, then the credit is reversed.</td>
    </tr>
    <tr>
      <td scope="row"><b>Fraud Protect Adjustment</b></td>
      <td><code translate="no">fraud protect adjustment</code></td>
      <td>Fraud Protect coverage for a chargeback on an order, or a reversal of that coverage after the chargeback is resolved in your favor.</td>
    </tr>
    <tr>
      <td scope="row"><b>Reserved Funds</b></td>
      <td><code translate="no">reserved_funds</code></td>
      <td>Funds that are added to or released from a <a href="https://help.shopify.com/en/manual/payments/shopify-payments/payouts/reserves.md">reserve</a>.</td>
    </tr>
    <tr>
      <td scope="row"><b>Bill Payment</b></td>
      <td><code translate="no">bill payment</code></td>
      <td>A Shopify bill that's paid from your Shopify Payments balance. On the <b>Payouts</b> page, the <b>Order</b> column displays the bill number.</td>
    </tr>
    <tr>
      <td scope="row"><b>Bill Refund</b></td>
      <td><code translate="no">bill refund</code></td>
      <td>A refund of a bill payment.</td>
    </tr>
    <tr>
      <td scope="row"><b>Marketplace sales tax</b></td>
      <td><code translate="no">marketplace sales tax</code></td>
      <td>Marketplace sales tax that's deducted for an order, such as an order from the <a href="https://help.shopify.com/en/manual/online-sales-channels/shop/sales-tax.md#payouts-and-transactions-reporting">Shop sales channel in the United States</a>, or returned when the order is refunded.</td>
    </tr>
    <tr>
      <td scope="row"><b>Capital repayment</b></td>
      <td><code translate="no">adjustment</code></td>
      <td>A <a href="https://help.shopify.com/en/manual/finance/shopify-capital.md">Shopify Capital</a> repayment that's deducted from your balance.</td>
    </tr>
    <tr>
      <td scope="row"><b>Credit repayment</b></td>
      <td><code translate="no">adjustment</code></td>
      <td>A <a href="https://help.shopify.com/en/manual/finance/shopify-credit/manage-account.md#remittances">Shopify Credit repayment</a> that's deducted from your balance.</td>
    </tr>
    <tr>
      <td scope="row"><b>Shop Cash Credit</b></td>
      <td><code translate="no">shop_cash_credit</code></td>
      <td>The Shop Cash portion of one or more orders. Other Shop Cash activity uses its own types. Learn more about <a href="https://help.shopify.com/en/manual/payments/shop-cash/payouts-and-reconciliation.md#shop-cash-transaction-types-in-payout-exports">Shop Cash transaction types</a>.</td>
    </tr>
    <tr>
      <td scope="row"><b>Adjustment</b></td>
      <td><code translate="no">adjustment</code></td>
      <td>A credit or debit to your balance that doesn't have its own type. Learn more about <a href="#adjustments">adjustments</a>.</td>
    </tr>
  </tbody>
</table>
</div>

### Adjustments {#adjustments}

An adjustment is a credit or debit to your Shopify Payments balance that isn't a charge or a refund. Some adjustments are linked to an order, and the **Order** column displays the order number. Other adjustments aren't linked to an order, so the **Order** column is empty.

Transactions with the **Adjustment** type can be for any of the following reasons:

* **Fee refund**: A refund of the fees for an order that you refunded.
* **Credit from Shopify**: A promotional credit or a goodwill credit, such as a credit from Shopify Support.
* **Correction of a financial anomaly**: A correction after a difference is found in your balance activity. A debit for this reason uses the **Anomaly Debit** type on the **Payouts** page.
* **Sales channel credit**: Funds that a sales channel app adds to your balance for an order.
* **Failed bank payment fee**: A fee for a customer's Automated Clearing House (ACH) bank payment in USD that failed.
* **Managed Markets correction**: A correction to a charge, refund, duty, import tax, or shipping label for an order that's sold through [Managed Markets](https://help.shopify.com/en/manual/international/managed-markets.md).
* **Marketplace sales tax reversal**: A reversal of a marketplace sales tax transaction.

If you need more information about an adjustment, then [contact Shopify Support](https://help.shopify.com/en/manual/your-account/contact-shopify-support.md).

## View your payouts

You can view your pending funds, scheduled payouts, and previous payouts from the Shopify admin. Payments are synced with their orders. This makes it easy to review the amount of funds that you receive for an individual order.

<div class="sections"><details open><summary id="desktop">Desktop</summary><ol>
<li>From your <a href="https://www.shopify.com/login?ui_locales=en">Shopify admin</a>, go to <strong>Finance</strong>.</li>
<li>In the <strong>Payouts</strong> section, click <strong>View payouts</strong>.</li>
</ol>
</details><details><summary id="mobile">Mobile</summary><ol>
<li><p>From the <a href="https://www.shopify.com/install/detect">Shopify app</a>, tap the <img src="https://cdn.shopify.com/shopifycloud/help-center/manual/admin-icons/MenuIcon.svg" alt="More" class="admin-icon" /> icon.</p>
</li>
<li><p>Tap <strong>Finance</strong>.</p>
</li>
<li><p>In the <strong>Payouts</strong> section, tap <strong>View payouts</strong>.</p>
</li>
</ol>
</details></div>

## Filtering payouts

You can filter your payouts by the following criteria:

* **Status**: Filter by payout status, such as **Scheduled**, **Deposited**, or **Failed**.
* **Payout date**: Filter by payout date, such as **Today**, **This week**, or **This month**.

## Payout status {#payout-status}

The **Payouts** page displays the current status of each payout:

<div>
<table>
  <caption>This table outlines the different payout statuses and provides a description for each status.</caption>
  <thead>
     <tr>
        <th scope="col"><b>Status</b></th>
        <th scope="col"><b>Description</b></th>
     </tr>
  </thead>
  <tbody>
     <tr>
        <th scope="row">Scheduled</th>
        <td>The payout is in the process of being sent to your bank account. In the United Kingdom and countries in the Single Euro Payments Area (SEPA), a payout might have the <b>Scheduled</b> status only on its payout date. Learn more about <a href="https://help.shopify.com/en/manual/payments/shopify-payments/payouts/lower-or-missing-payouts.md#payout-not-scheduled">upcoming payouts that aren't listed as Scheduled</a>.</td>
     </tr>
     <tr>
        <th scope="row">Deposited</th>
        <td>The payout was sent to your bank. This doesn't mean that you have the funds in your bank account. Your bank might still need to process and deposit the funds into your account, which typically takes between 1-3 business days depending on your bank.</td>
     </tr>
     <tr>
        <th scope="row">Failed</th>
        <td>Your bank <a href="https://help.shopify.com/en/manual/payments/shopify-payments/payouts/failed-payouts.md">failed to successfully process the payout</a>, and the funds weren't deposited. You should follow the prompts in your Shopify admin to learn about next steps.</td>
     </tr>
     <tr>
        <th scope="row">Withdrawn</th>
        <td>The withdrawal request was sent to your bank. This doesn't mean that the funds have been removed from your bank account. Your bank might still need to process the request, which typically takes between 1-3 business days depending on your bank. This status only applies in regions where Shopify Payments debits negative balances.</td>
     </tr>
  </tbody>
</table>
</div>

## View a specific payout {#view-a-payout}

You can review the details and transactions of a specific payout.

#### Steps:

1. From your Shopify admin, go to **Finance** > [**Payouts**](https://admin.shopify.com/payments/payouts).

2. Click the payout date.
3. Click the payout that you want to review.

If a payout includes the amount of a [failed payout](https://help.shopify.com/en/manual/payments/shopify-payments/payouts/failed-payouts.md) that was retried, then the payout details display the amount that was added or deducted for the failed payout.

For more information about the status of a specific payout, you can reach out to the bank connected to your Shopify Payments account and provide them with the payout's bank reference number. You can copy the bank reference number from the payout details.

## View all transactions

Clicking **View transactions** on the **Payouts** page lists all transactions associated with all of your payouts.

Transactions share the same [status](#payout-status) as payouts with the addition of the **Pending** status. Transactions marked as **Pending** are for sales that you've made, but that haven't been added to a payout and sent to your bank account yet. The Payout Date for pending transactions is an estimate only.

## Export your payouts and transactions {#export-transactions}

You can export a list of your payouts to a CSV file, with one row for each payout. You can also export the transactions for a specific payout, your pending transactions, or all of your transactions, to a CSV file. The transaction exports contain the same [transaction CSV file columns](#csv-file-columns).

<aside class="note"><h4>Note</h4><p>Exported CSV files are emailed to you and the Shopify store owner.</p>
</aside>

### Export your payouts {#export-payouts}

You can export a list of your payouts, either all of them or the payouts within a date range. Each row of the file is one payout, with its totals. Use this export when you need a summary of your payouts, for example for one month. To export the transactions that make up a payout, [export a specific payout](#export-a-payout) instead.

#### Steps:

1. From your Shopify admin, go to **Finance** > [**Payouts**](https://admin.shopify.com/payments/payouts).

2. Click **Export**.
3. Select the payouts that you want to export:
   * **All payouts**: Exports all of your payouts.
   * **All payouts by date**: Exports the payouts within a date range.
4. Select a CSV file type, and then click **Export payouts**.

The exported file name starts with `payouts_export`, for example `payouts_export_1.csv`. Large exports are delivered as compressed `.zip` files. The file contains the following columns: <span translate="no">**Payout Date**</span>, <span translate="no">**Status**</span>, <span translate="no">**Charges**</span>, <span translate="no">**Refunds**</span>, <span translate="no">**Adjustments**</span>, <span translate="no">**Marketplace Sales Tax**</span>, <span translate="no">**Advances**</span>, <span translate="no">**Reserved Funds**</span>, <span translate="no">**Fees**</span>, <span translate="no">**Retried Amount**</span>, <span translate="no">**Total**</span>, <span translate="no">**Currency**</span>, and <span translate="no">**Bank Reference**</span>. If your store has more than one business entity, then the file also contains <span translate="no">**Business Entity Name**</span> and <span translate="no">**Business Entity ID**</span>. If your store uses Managed Markets, then the file also contains <span translate="no">**Duties and import taxes**</span> and <span translate="no">**Labels**</span>.

### Export a specific payout {#export-a-payout}

You can export only the transactions that are included in a specific payout. Use this export when you need to reconcile one payout or bank deposit.

#### Steps:

1. From your Shopify admin, go to **Finance** > [**Payouts**](https://admin.shopify.com/payments/payouts).

2. Click the payout date, and then click the payout that you want to export.
3. Optional: To export only some of the payout's transactions, search or filter the transactions in the payout details.
4. In the payout details, click the <img src="https://cdn.shopify.com/shopifycloud/help-center/manual/admin-icons/ExportIcon.svg" alt="Export" class="admin-icon" /> icon.
5. Click **Export payout transactions**.

### Export pending transactions {#export-pending-transactions}

You can export the transactions that haven't been added to a payout yet.

#### Steps:

1. From your Shopify admin, go to **Finance** > [**Payouts**](https://admin.shopify.com/payments/payouts).

2. Click **Pending**.
3. Click the <img src="https://cdn.shopify.com/shopifycloud/help-center/manual/admin-icons/ExportIcon.svg" alt="Export" class="admin-icon" /> icon.
4. Click **Export pending transactions**.

### Export all transactions {#export-all-transactions}

You can export all of your transactions, the transactions that match your search or filters, or the transactions within a date range.

#### Steps:

1. From your Shopify admin, go to **Finance** > [**Payouts**](https://admin.shopify.com/payments/payouts).

2. Click **View transactions**.
3. Optional: To export only some transactions, search or filter the transactions.
4. Click **Export**.
5. Select the transactions that you want to export:
   * **Current page**
   * **All items**: Exports all of your transactions, even if you've searched or filtered them.
   * **Items matching your search**: Exports only the transactions that match your search or filters.
   * **Items by date**: Exports the transactions within a date range.
6. Select a CSV file type, and then click **Export items**.

### Transaction CSV file columns {#csv-file-columns}

The transaction CSV file contains the following information:

<div>
<table class="varlist">
<caption>Shopify Payments payouts CSV file columns and descriptions</caption>
  <col style="width:33%">
  <col style="width:67%">
<thead>
  <tr>
    <th scope="col"><b>Column</b></th>
    <th scope="col"><b>Description</b></th>
  </tr>
</thead>
<tbody>
  <tr>
    <td scope="row" translate="no"><strong>Transaction Date</strong></td>
    <td>The date and time that the transaction occurred, including the time zone. Example: <code>2017-06-20 11:26:40 -0400</code></td>
  </tr>
  <tr>
    <td scope="row" translate="no"><strong>Type</strong></td>
    <td>The type of transaction. Example: <code translate="no">charge</code>, <code translate="no">refund</code>, or <code translate="no">adjustment</code>. Learn more about <a href="#transaction-types">transaction types</a>.</td>
  </tr>
  <tr>
    <td scope="row" translate="no"><strong>Order</strong></td>
    <td>The number associated with the order. This column is empty for transactions that aren't linked to an order, such as reserved funds and some adjustments.</td>
  </tr>
  <tr>
    <td scope="row" translate="no"><strong>Card Brand</strong></td>
    <td>The type of card used for the transaction. Example: <code>visa</code></td>
  </tr>
  <tr>
    <td scope="row" translate="no"><strong>Card Source</strong></td>
    <td>The method by which the card was charged. Example: <code>swiped</code></td>
  </tr>
  <tr>
    <td scope="row" translate="no"><strong>Payout Status</strong></td>
    <td>The payout status of the transaction. Example: <code>pending</code></td>
  </tr>
  <tr>
    <td scope="row" translate="no"><strong>Payout Date</strong></td>
    <td>The date that the payout was sent to your bank. For pending transactions, this date is an estimate.</td>
  </tr>
  <tr>
    <td scope="row" translate="no"><strong>Payout ID</strong></td>
    <td>The ID of the payout that includes the transaction. This column is empty for pending transactions.</td>
  </tr>
  <tr>
    <td scope="row" translate="no"><strong>Available On</strong></td>
    <td>The date that the funds from the transaction become available to include in a payout.</td>
  </tr>
  <tr>
    <td scope="row" translate="no"><strong>Amount</strong></td>
    <td>The amount of the transaction, in the currency in the <b translate="no">Currency</b> column.</td>
  </tr>
  <tr>
    <td scope="row" translate="no"><strong>Fee</strong></td>
    <td>The fee applied to the transaction, in the currency in the <b translate="no">Currency</b> column.</td>
  </tr>
  <tr>
    <td scope="row" translate="no"><strong>Net</strong></td>
    <td>The difference between the amount and the fee.</td>
  </tr>
  <tr>
    <td scope="row" translate="no"><strong>Checkout</strong></td>
    <td>The number of the checkout that the order was placed from, when it's available.</td>
  </tr>
  <tr>
    <td scope="row" translate="no"><strong>Payment Method Name</strong></td>
    <td>The type of payment method that the customer used. Example: <code translate="no">card</code></td>
  </tr>
  <tr>
    <td scope="row" translate="no"><strong>Presentment Amount</strong></td>
    <td>The amount of the payment or refund that the transaction is linked to, in the currency in the <b translate="no">Presentment Currency</b> column. For a charge, this is the amount that the customer paid. For a refund, it's the refunded amount. For other transactions that are linked to a payment, such as chargebacks, it's the amount of that payment. This column is empty for transactions that aren't linked to a payment or refund.</td>
  </tr>
  <tr>
    <td scope="row" translate="no"><strong>Presentment Currency</strong></td>
    <td>The currency that the customer paid in. Example: <code translate="no">GBP</code></td>
  </tr>
  <tr>
    <td scope="row" translate="no"><strong>Currency</strong></td>
    <td>The currency of the <b translate="no">Amount</b>, <b translate="no">Fee</b>, and <b translate="no">Net</b> columns, which is usually the payout currency of the transaction. Example: <code translate="no">EUR</code></td>
  </tr>
</tbody>
</table>
</div>

Depending on your store, the CSV file can include more columns. The <strong translate="no">VAT</strong>, <strong translate="no">GST</strong>, or <strong translate="no">Effective Fee (%)</strong> column is included for the tax or fee information that applies in your region. The <strong translate="no">Business Entity Name</strong> and <strong translate="no">Business Entity ID</strong> columns are included if your store has more than one business entity.

### Currency in CSV files {#csv-currency}

The amounts in an exported CSV file of your transactions are usually in the payout currency of each transaction, which can be different from your store currency. The <strong translate="no">Currency</strong> column lists the currency of each row. The columns use the following currencies:

* <strong translate="no">Amount</strong>, <strong translate="no">Fee</strong>, and <strong translate="no">Net</strong>: These columns use the currency in the <strong translate="no">Currency</strong> column, which is usually the payout currency of the transaction. In some cases, a row for the Shop Cash credit of a single order uses your store currency instead.
* <strong translate="no">Presentment Amount</strong>: This column uses the currency that the customer paid in, which is listed in the <strong translate="no">Presentment Currency</strong> column.

If a customer pays in a currency that you don't receive payouts in, then the payment is converted to your default payout currency. The <strong translate="no">Amount</strong>, <strong translate="no">Fee</strong>, and <strong translate="no">Net</strong> columns contain the converted amounts. Learn more about the [considerations for Multi-Currency Payouts](https://help.shopify.com/en/manual/payments/shopify-payments/store-currency/payouts-in-multiple-currencies.md#considerations-for-multi-currency-payouts).

For example, your payout currency is EUR, and a customer pays £50 GBP for an order. In the CSV file, the <strong translate="no">Amount</strong>, <strong translate="no">Fee</strong>, and <strong translate="no">Net</strong> columns contain the converted amounts in EUR, and the <strong translate="no">Currency</strong> column lists EUR. The <strong translate="no">Presentment Amount</strong> column contains the amount in GBP that the customer paid, and the <strong translate="no">Presentment Currency</strong> column lists GBP.

The [Shopify Payments activity report](https://help.shopify.com/en/manual/payments/shopify-payments/payouts/payouts-activity-report.md) uses the payout currency that you select for the report.
