# MarketS — Analytics Requirements

**Version:** 1.0  
**Project:** MarketS — Marketplace Intelligence & Decision System  
**Status:** Initial requirements

## 1. Purpose

The purpose of the analytics system is to provide MarketS management and operational teams with reliable information about business performance, customers, sellers, products, marketing campaigns, and logistics.

The system should support data-driven decisions and help identify business problems and growth opportunities.

## 2. Analytics Modules and Users

### 2.1 Executive Analytics

**Target users:** CEO, Senior Management.

**Required metrics and reports:**
- Quarterly GMV and its trend.
- Number of orders by country and region.
- Top products by number of orders.
- Quarterly Net Revenue.
- Company expenses by category.

**Business decisions:**
- Evaluate overall business performance.
- Identify high-performing regions.
- Understand product demand.
- Monitor platform revenue and expenses.
- Identify opportunities for business growth.

### 2.2 Customer Analytics

**Target users:** Customer Manager, CRM Team.

**Required metrics and reports:**
- Repeat purchases by product.
- Product Return Rate.
- New and active customers over time.
- Repeat Purchase Rate by country.
- Customer purchasing behavior.

**Business decisions:**
- Identify products with frequent repeat purchases.
- Understand customer retention.
- Identify customer segments with high return rates.
- Develop customer retention strategies.

### 2.3 Seller Analytics

**Target users:** Seller Manager.

**Required metrics and reports:**
- Cancelled orders by seller.
- Delivery delays by seller.
- Delivery Delay Rate by seller.
- GMV and order volume by seller.

**Business decisions:**
- Identify sellers with frequent cancellations.
- Monitor seller delivery performance.
- Identify sellers requiring additional support or control.
- Evaluate seller contribution to marketplace revenue.

### 2.4 Product / Category Analytics

**Target users:** Category Managers, Product Managers.

**Required metrics and reports:**
- Return Rate by product category.
- Product popularity across countries.
- Top products by number of orders.
- Product demand by category and region.

**Business decisions:**
- Identify popular product categories.
- Detect categories with high return rates.
- Understand demand across different markets.
- Identify products and categories requiring attention.

### 2.5 Marketing Analytics

**Target users:** Marketing Manager, Marketing Team.

**Required metrics and reports:**
- Advertising clicks by campaign.
- Customers acquired by product category.
- Advertising spend by category.
- Conversion Rate.
- Return on Advertising Spend (ROAS).

**Business decisions:**
- Identify campaigns attracting the most clicks.
- Evaluate which product categories attract customers.
- Monitor advertising expenses.
- Optimize marketing budget allocation.

### 2.6 Operations Analytics

**Target users:** Operations Manager, Logistics Manager.

**Required metrics and reports:**
- Delivery delays by region.
- Returns by customer segment.
- Delivery delay responsibility: seller or logistics partner.
- On-time Delivery Rate.
- Delivery performance by logistics partner.

**Business decisions:**
- Identify regions with frequent delivery delays.
- Understand return-related operational patterns.
- Determine where delivery delays originate.
- Improve logistics processes and delivery performance.

## 3. Common Report Filters

The following filters should be available across relevant analytical modules:

1. **Date / Period:** Day, Month, Quarter, Year.
2. **Country / Region:** Geographic analysis.
3. **Product Category:** Product category comparison.
4. **Seller:** Seller-level performance analysis.

Filters should be applied only where relevant to the report and underlying data.

## 4. Data Requirements and Assumptions

- The platform operates internationally.
- MarketS uses a hybrid delivery model: seller-managed delivery and delivery organized by MarketS through logistics partners.
- Seller and logistics partner responsibilities must be distinguishable when analyzing delivery delays.
- Marketing analysis requires campaign and advertising cost data.
- Expense analysis requires financial expense records.
- Customer analysis requires customer identifiers and order history.
- Product popularity in the Executive module is primarily measured by order count.
- Top Products by GMV may be provided as an additional financial ranking.

## 5. Important KPI Definitions

The system must use consistent KPI definitions from the KPI Dictionary.

Net Revenue represents platform commission revenue after refunded commissions under the project's simplified definition. It must not be interpreted as net profit.

Delivery Delay Rate must be calculated using eligible deliveries and a clearly defined delay condition.

Product Return Rate and Repeat Purchase Rate must use consistent observation periods and documented calculation rules.

## 6. Initial Scope

The first version of MarketS Analytics will focus on six modules:

- Executive Analytics
- Customer Analytics
- Seller Analytics
- Product / Category Analytics
- Marketing Analytics
- Operations Analytics

The requirements may be adjusted after selecting and profiling the actual dataset.

## 7. Expected Outcome

The analytics system should provide management and operational teams with consistent KPIs, useful comparisons, clear trends, and actionable insights to support business decisions.