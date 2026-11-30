# MarketS — Data Profiling Report

**Project:** MarketS
**Dataset:** Olist Brazilian E-Commerce Public Dataset
**Analysis:** Day 8
**Pandas version:** 3.1.2

---

## 1. Dataset Overview

| Table | Rows | Columns |
|---|---:|---:|
| customers | 99,441 | 5 |
| geolocation | 1,000,163 | 5 |
| orders | 99,441 | 8 |
| order_items | 112,650 | 7 |
| order_payments | 103,886 | 5 |
| order_reviews | 99,224 | 7 |
| products | 32,951 | 9 |
| sellers | 3,095 | 4 |
| category_translation | 71 | 2 |

## 2. Missing Values Analysis

### customers

No missing values detected.

### geolocation

No missing values detected.

### orders

| Column | Missing values | Missing % |
|---|---:|---:|
| order_approved_at | 160 | 0.16% |
| order_delivered_carrier_date | 1,783 | 1.79% |
| order_delivered_customer_date | 2,965 | 2.98% |

### order_items

No missing values detected.

### order_payments

No missing values detected.

### order_reviews

| Column | Missing values | Missing % |
|---|---:|---:|
| review_comment_title | 87,656 | 88.34% |
| review_comment_message | 58,247 | 58.70% |

### products

| Column | Missing values | Missing % |
|---|---:|---:|
| product_category_name | 610 | 1.85% |
| product_name_lenght | 610 | 1.85% |
| product_description_lenght | 610 | 1.85% |
| product_photos_qty | 610 | 1.85% |
| product_weight_g | 2 | 0.01% |
| product_length_cm | 2 | 0.01% |
| product_height_cm | 2 | 0.01% |
| product_width_cm | 2 | 0.01% |

### sellers

No missing values detected.

### category_translation

No missing values detected.


## 3. Product Missingness Patterns

| Missing fields pattern | Products |
|---|---:|
| No missing values | 32,340 |
| product_category_name, product_name_lenght, product_description_lenght, product_photos_qty | 609 |
| product_weight_g, product_length_cm, product_height_cm, product_width_cm | 1 |
| product_category_name, product_name_lenght, product_description_lenght, product_photos_qty, product_weight_g, product_length_cm, product_height_cm, product_width_cm | 1 |

## 4. Missing Order Dates by Status

| Status | Total | Missing approved | Missing carrier | Missing delivered |
|---|---:|---:|---:|---:|
| approved | 2 | 0 | 2 | 2 |
| canceled | 625 | 141 | 550 | 619 |
| created | 5 | 5 | 5 | 5 |
| delivered | 96,478 | 14 | 2 | 8 |
| invoiced | 314 | 0 | 314 | 314 |
| processing | 301 | 0 | 301 | 301 |
| shipped | 1,107 | 0 | 0 | 1,107 |
| unavailable | 609 | 0 | 609 | 609 |

## 5. Duplicate Analysis

| Table | Rows | Duplicate groups | Additional duplicate rows |
|---|---:|---:|---:|
| customers | 99,441 | 0 | 0 |
| geolocation | 1,000,163 | 128,174 | 261,831 |
| orders | 99,441 | 0 | 0 |
| order_items | 112,650 | 0 | 0 |
| order_payments | 103,886 | 0 | 0 |
| order_reviews | 99,224 | 0 | 0 |
| products | 32,951 | 0 | 0 |
| sellers | 3,095 | 0 | 0 |
| category_translation | 71 | 0 | 0 |

## 6. Geolocation Analysis

- Total rows: 1,000,163
- Unique ZIP codes: 19,015
- ZIP codes with multiple rows: 17,972
- Unique coordinates: 718,463
- Duplicate coordinate groups: 0
- Duplicate ZIP + coordinate rows: 280,009

## 7. Date Range Analysis

| Table | Column | Minimum date | Maximum date | Valid dates |
|---|---|---|---|---:|
| orders | order_purchase_timestamp | 2016-09-04 21:15:19 | 2018-10-17 17:30:18 | 99,441 |
| orders | order_approved_at | 2016-09-15 12:16:38 | 2018-09-03 17:40:06 | 99,281 |
| orders | order_delivered_carrier_date | 2016-10-08 10:34:01 | 2018-09-11 19:48:28 | 97,658 |
| orders | order_delivered_customer_date | 2016-10-11 13:46:32 | 2018-10-17 13:22:46 | 96,476 |
| orders | order_estimated_delivery_date | 2016-09-30 00:00:00 | 2018-11-12 00:00:00 | 99,441 |
| order_items | shipping_limit_date | 2016-09-19 00:15:34 | 2020-04-09 22:35:08 | 112,650 |
| order_reviews | review_creation_date | 2016-10-02 00:00:00 | 2018-08-31 00:00:00 | 99,224 |
| order_reviews | review_answer_timestamp | 2016-10-07 18:32:28 | 2018-10-29 12:27:35 | 99,224 |

## 8. Numeric Distributions and Outliers

| Table | Field | Count | Min | Q1 | Median | Mean | Q3 | Max | IQR outliers |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| order_items | price | 112,650 | 0.85 | 39.90 | 74.99 | 120.65 | 134.90 | 6735.00 | 8,427 |
| order_items | freight_value | 112,650 | 0.00 | 13.08 | 16.26 | 19.99 | 21.15 | 409.68 | 12,134 |
| order_payments | payment_value | 103,886 | 0.00 | 56.79 | 100.00 | 154.10 | 171.84 | 13664.08 | 7,981 |
| order_payments | payment_installments | 103,886 | 0.00 | 1.00 | 1.00 | 2.85 | 4.00 | 24.00 | 6,313 |
| order_reviews | review_score | 99,224 | 1.00 | 4.00 | 5.00 | 4.09 | 5.00 | 5.00 | 14,575 |
| products | product_name_lenght | 32,341 | 5.00 | 42.00 | 51.00 | 48.48 | 57.00 | 76.00 | 290 |
| products | product_description_lenght | 32,341 | 4.00 | 339.00 | 595.00 | 771.50 | 972.00 | 3992.00 | 2,078 |
| products | product_photos_qty | 32,341 | 1.00 | 1.00 | 1.00 | 2.19 | 3.00 | 20.00 | 849 |
| products | product_weight_g | 32,949 | 0.00 | 300.00 | 700.00 | 2276.47 | 1900.00 | 40425.00 | 4,551 |
| products | product_length_cm | 32,949 | 7.00 | 18.00 | 25.00 | 30.82 | 38.00 | 105.00 | 1,380 |
| products | product_height_cm | 32,949 | 2.00 | 8.00 | 13.00 | 16.94 | 21.00 | 105.00 | 1,892 |
| products | product_width_cm | 32,949 | 6.00 | 15.00 | 20.00 | 23.20 | 30.00 | 118.00 | 912 |

## 9. Zero Values Analysis

| Table | Field | Zero values |
|---|---|---:|
| order_items | price | 0 |
| order_items | freight_value | 383 |
| order_payments | payment_value | 9 |
| order_payments | payment_installments | 2 |
| products | product_weight_g | 4 |
| products | product_length_cm | 0 |
| products | product_height_cm | 0 |
| products | product_width_cm | 0 |

## 10. Preliminary Observations

- The geolocation table contains repeated geographical records.
- Product records contain several missingness patterns.
- Missing order timestamps are associated with order statuses.
- Numeric fields contain statistical outliers identified using the IQR method.
- Statistical outliers are not automatically data errors.
- Potential logical inconsistencies require separate validation during Day 9.