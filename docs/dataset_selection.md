### Dataset Size and Time Coverage

**Total tables:** 9  
**Total records:** 1,550,922  
**Approximate total file size:** 120.35 MB

**Order date coverage:**
- First order: 2016-09-04
- Last order: 2018-10-17
- Missing or invalid purchase timestamps: 0

**Important limitation:** The dataset does not cover the entire 2018 calendar year. The available order data ends on October 17, 2018.

**Record counts:**

| Table | Rows |
|---|---:|
| customers | 99,441 |
| geolocation | 1,000,163 |
| orders | 99,441 |
| order_items | 112,650 |
| order_payments | 103,886 |
| order_reviews | 99,224 |
| products | 32,951 |
| sellers | 3,095 |
| product_category_translation | 71 |### Dataset Suitability and Limitations

**Suitable analytical areas:**
- Sales and GMV analysis
- Customer behavior and repeat purchases
- Seller performance
- Product and category performance
- Delivery performance

**Partially supported analytical areas:**
- Returns analysis: the dataset contains order and review information but does not provide a complete return transaction history.
- Financial analytics: commission revenue and operating expense data are unavailable.

**Unsupported analytical areas:**
- Marketing campaign performance
- Advertising spend and ROAS
- Actual marketplace commission revenue
- Net Revenue based on marketplace commissions

**Project decision:**

The Olist dataset is suitable as the primary data source for the MarketS analytics portfolio project.

The project will use real Olist data while retaining the original MarketS business context as a hypothetical international marketplace.

All unavailable KPIs will be explicitly marked as unsupported or excluded from quantitative analysis. No missing business data will be fabricated.