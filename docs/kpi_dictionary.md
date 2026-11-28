# MarketS — KPI Dictionary

**Project:** Marketplace Intelligence & Decision System  
**Company:** MarketS  
**Version:** 1.1

---

## 1. Revenue & Growth Metrics

### KPI 01 — GMV (Gross Merchandise Value)

**Description:** Total monetary value of merchandise sold through the marketplace.

**Formula:**

\[
GMV = \sum OrderItemAmount
\]

**Example:**

$100 + $200 + $150 = $450

**Unit:** USD

**Limitations:**
- GMV is not marketplace revenue.
- Cancelled orders should not contribute to completed sales.
- Returns must be handled consistently with the selected GMV definition.

---

### KPI 02 — Net Revenue

**Description:** Marketplace revenue after commission refunds.

**Formula:**

\[
NetRevenue = CommissionRevenue - RefundedCommission
\]

**Example:**

$5,000 - $400 = $4,600

**Unit:** USD

**Limitations:**
- This is a simplified analytical definition.
- Net Revenue is not the same as net profit.
- Operating expenses are not included.

---

### KPI 03 — Orders

**Description:** Total number of unique orders placed on the marketplace.

**Formula:**

\[
Orders = COUNT(DISTINCT\ OrderID)
\]

**Example:**

1,000 unique Order IDs = 1,000 orders.

**Unit:** Orders

**Limitations:**
- One order can contain multiple products.
- Product quantity must not be confused with order count.

---

### KPI 04 — AOV (Average Order Value)

**Description:** Average monetary value of an order.

**Formula:**

\[
AOV = \frac{GMV}{Orders}
\]

**Example:**

$50,000 / 1,000 = $50

**Unit:** USD per order

**Limitations:**
- Use the same reporting period for GMV and Orders.
- Count unique orders.
- Define consistently how cancellations and returns affect GMV.

---

### KPI 05 — Take Rate

**Description:** Percentage of GMV earned by MarketS through commissions.

**Formula:**

\[
TakeRate = \frac{CommissionRevenue}{GMV}\times100
\]

**Example:**

($5,000 / $50,000) × 100 = 10%

**Unit:** Percentage (%)

**Limitations:**
- Use commission revenue before commission refunds for the gross Take Rate.
- Do not confuse Take Rate with profit margin.
- GMV must be greater than zero.

---

## 2. Order Quality Metrics

### KPI 06 — Cancellation Rate

**Description:** Percentage of placed orders that were cancelled.

**Formula:**

\[
CancellationRate =
\frac{CancelledOrders}{PlacedOrders}\times100
\]

**Example:**

(50 / 1,000) × 100 = 5%

**Unit:** Percentage (%)

**Limitations:**
- Use unique orders.
- Define the reporting cohort consistently.
- Distinguish customer cancellations from seller cancellations where possible.

---

### KPI 07 — Return Rate

**Description:** Percentage of delivered orders that were returned.

**Formula:**

\[
ReturnRate =
\frac{ReturnedOrders}{DeliveredOrders}\times100
\]

**Example:**

(90 / 900) × 100 = 10%

**Unit:** Percentage (%)

**Limitations:**
- Use delivered orders as the denominator.
- Attribute returns consistently to the original delivery cohort.
- Order-level returns and item-level returns must be calculated separately.

---

## 3. Customer Metrics

### KPI 08 — Repeat Purchase Rate

**Description:** Percentage of purchasing customers who made at least two purchases during the observation period.

**Formula:**

\[
RepeatPurchaseRate =
\frac{RepeatCustomers}{PurchasingCustomers}\times100
\]

**Example:**

(300 / 1,000) × 100 = 30%

**Unit:** Percentage (%)

**Limitations:**
- Define a consistent observation period.
- Count unique customers.
- Consider whether customers had enough time to make another purchase.

---

## 4. Delivery Metrics

### KPI 09 — On-time Delivery Rate

**Description:** Percentage of eligible delivered orders completed on or before the promised delivery date.

**Formula:**

\[
OnTimeDeliveryRate =
\frac{OnTimeDeliveries}{EligibleDeliveredOrders}\times100
\]

**Example:**

(810 / 900) × 100 = 90%

**Unit:** Percentage (%)

**Limitations:**
- Requires actual and promised delivery dates.
- Exclude records without valid delivery information.
- Compare Seller-managed and Platform-managed delivery separately.

---

## 5. KPI Data Requirements

The following data fields are required to calculate the KPIs:

**Financial Data**
- Order ID
- Product Amount
- Commission Amount
- Refunded Commission
- Currency

**Customer Data**
- Customer ID
- Order Date

**Product Data**
- Product ID
- Product Category
- Product Quantity

**Order Data**
- Order Status
- Cancellation Date
- Return Status
- Return Date

**Delivery Data**
- Seller ID
- Delivery Model
- Promised Delivery Date
- Actual Delivery Date
- Country
- Region

---

## 6. General Calculation Rules

1. All monetary calculations must use a consistent currency.
2. Every KPI must have a clearly defined reporting period.
3. Unique IDs must be used where appropriate to avoid duplicate counting.
4. NULL values must be handled consistently.
5. Numerators and denominators must follow the same cohort and reporting rules.
6. Business metrics must be validated against the source data.
7. KPI definitions must remain consistent between SQL and Power BI.

---

**Document Status:** Initial KPI Dictionary  
**Next Step:** Analytical Requirements & Reporting Structure