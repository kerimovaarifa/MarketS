# Data Inventory

## 1. Overview

**Dataset:** Olist Brazilian E-Commerce Public Dataset

**Source:** Kaggle

**Total tables:** 9

**Total records:** 1,550,922

**Approximate total file size:** 120.35 MB

**Data format:** CSV

This document describes the structure, purpose, columns, candidate primary keys, relationships, and initial data quality findings for all nine tables in the Olist dataset.

---

## 2. Table Inventory

### 2.1 customers

**File:** `olist_customers_dataset.csv`

**Rows:** 99,441

**Purpose:** Stores customer information and geographical attributes.

**Columns:**
- `customer_id` — customer identifier associated with an order.
- `customer_unique_id` — unique customer identifier across customer records.
- `customer_zip_code_prefix` — customer's ZIP code prefix.
- `customer_city` — customer's city.
- `customer_state` — customer's state.

**Primary Key:** `customer_id`

**Grain:** One record per `customer_id`.

**Business Use:**
- Customer segmentation.
- Customer geography analysis.
- Repeat purchase analysis.
- Customer behavior analysis.

### 2.2 geolocation

**File:** `olist_geolocation_dataset.csv`

**Rows:** 1,000,163

**Purpose:** Stores geographical information associated with Brazilian ZIP code prefixes.

**Columns:**
- `geolocation_zip_code_prefix` — ZIP code prefix.
- `geolocation_lat` — latitude.
- `geolocation_lng` — longitude.
- `geolocation_city` — city.
- `geolocation_state` — state.

**Primary Key:** Not established. Requires further investigation.

**Grain:** One geographical observation. ZIP code prefixes may appear in multiple records.

**Business Use:**
- Geographical analysis.
- Customer and seller location analysis.
- Regional delivery analysis.
- Mapping and geographical visualization.

### 2.3 order_items

**File:** `olist_order_items_dataset.csv`

**Rows:** 112,650

**Purpose:** Stores individual product items included in customer orders.

**Columns:**
- `order_id` — order identifier.
- `order_item_id` — sequential item number within an order.
- `product_id` — product identifier.
- `seller_id` — seller identifier.
- `shipping_limit_date` — seller shipping deadline.
- `price` — product price.
- `freight_value` — shipping cost.

**Primary Key:** `(order_id, order_item_id)`

**Foreign Keys:**
- `order_id` → orders.order_id
- `product_id` → products.product_id
- `seller_id` → sellers.seller_id

**Grain:** One record per product item within an order.

**Business Use:**
- GMV calculation.
- Product and category performance.
- Seller performance.
- Average Order Value calculation.
- Shipping cost analysis.

### 2.4 order_payments

**File:** `olist_order_payments_dataset.csv`

**Rows:** 103,886

**Purpose:** Stores payment information associated with customer orders.

**Columns:**
- `order_id` — order identifier.
- `payment_sequential` — sequential payment number within an order.
- `payment_type` — payment method.
- `payment_installments` — number of installments.
- `payment_value` — payment amount.

**Primary Key:** `(order_id, payment_sequential)`

**Foreign Key:**
- `order_id` → orders.order_id

**Grain:** One record per payment sequence within an order.

**Business Use:**
- Payment method analysis.
- Payment amount analysis.
- Installment analysis.
- Revenue-related analysis.

### 2.5 order_reviews

**File:** `olist_order_reviews_dataset.csv`

**Rows:** 99,224

**Purpose:** Stores customer reviews and satisfaction scores associated with orders.

**Columns:**
- `review_id` — review identifier.
- `order_id` — order identifier.
- `review_score` — customer review score.
- `review_comment_title` — review title.
- `review_comment_message` — review text.
- `review_creation_date` — review creation date.
- `review_answer_timestamp` — review response timestamp.

**Proposed Primary Key:** `(review_id, order_id)`

**Foreign Key:**
- `order_id` → orders.order_id

**Grain:** One record per `review_id` and `order_id` combination.

**Business Use:**
- Customer satisfaction analysis.
- Review score analysis.
- Customer experience analysis.
- Relationship between reviews and order performance.

### 2.6 orders

**File:** `olist_orders_dataset.csv`

**Rows:** 99,441

**Purpose:** Stores order information, statuses, and delivery timestamps.

**Columns:**
- `order_id` — order identifier.
- `customer_id` — customer identifier.
- `order_status` — current order status.
- `order_purchase_timestamp` — order purchase timestamp.
- `order_approved_at` — order approval timestamp.
- `order_delivered_carrier_date` — date the order was handed to the carrier.
- `order_delivered_customer_date` — date the order was delivered to the customer.
- `order_estimated_delivery_date` — estimated delivery date.

**Primary Key:** `order_id`

**Foreign Key:**
- `customer_id` → customers.customer_id

**Grain:** One record per order.

**Business Use:**
- Order volume analysis.
- Cancellation analysis.
- Delivery performance analysis.
- Customer purchase history.
- Order status analysis.

### 2.7 products

**File:** `olist_products_dataset.csv`

**Rows:** 32,951

**Purpose:** Stores product catalog information and physical product attributes.

**Columns:**
- `product_id` — product identifier.
- `product_category_name` — product category in Portuguese.
- `product_name_lenght` — product name length.
- `product_description_lenght` — product description length.
- `product_photos_qty` — number of product photos.
- `product_weight_g` — product weight in grams.
- `product_length_cm` — product length in centimeters.
- `product_height_cm` — product height in centimeters.
- `product_width_cm` — product width in centimeters.

**Primary Key:** `product_id`

**Foreign Key:**
- `product_category_name` → product_category_name_translation.product_category_name

**Grain:** One record per product.

**Business Use:**
- Product performance analysis.
- Category performance analysis.
- Product attribute analysis.
- Product demand analysis.

### 2.8 sellers

**File:** `olist_sellers_dataset.csv`

**Rows:** 3,095

**Purpose:** Stores seller information and geographical attributes.

**Columns:**
- `seller_id` — seller identifier.
- `seller_zip_code_prefix` — seller ZIP code prefix.
- `seller_city` — seller city.
- `seller_state` — seller state.

**Primary Key:** `seller_id`

**Business Use:**
- Seller performance analysis.
- Seller geographical analysis.
- Seller order volume analysis.
- Seller delivery performance analysis.

### 2.9 product_category_name_translation

**File:** `product_category_name_translation.csv`

**Rows:** 71

**Purpose:** Maps Portuguese product category names to English translations.

**Columns:**
- `product_category_name` — original Portuguese category name.
- `product_category_name_english` — English category name.

**Primary Key:** `product_category_name`

**Grain:** One record per translated product category.

**Business Use:**
- Category name translation.
- Product category reporting.
- English-language dashboard labels.

---

## 3. Grain of Tables

Grain defines what one individual row represents in a dataset.

| Table | Grain |
|---|---|
| customers | One customer record per customer_id |
| geolocation | One geographical observation |
| order_items | One product item within an order |
| order_payments | One payment sequence within an order |
| order_reviews | One review_id and order_id combination |
| orders | One order per order_id |
| products | One product per product_id |
| sellers | One seller per seller_id |
| product_category_name_translation | One translated category |

**Important:** The grain of each table must be considered when joining tables and calculating KPIs.

For example, one order may contain multiple product items and multiple payment records. Joining these tables without controlling their granularity can duplicate monetary values and produce incorrect GMV calculations.

---

## 4. Primary Key Validation

Candidate keys were checked for duplicate and empty values.

| Table | Candidate Key | Duplicate Keys | Empty Keys |
|---|---|---:|---:|
| customers | customer_id | 0 | 0 |
| orders | order_id | 0 | 0 |
| products | product_id | 0 | 0 |
| sellers | seller_id | 0 | 0 |
| order_items | order_id + order_item_id | 0 | 0 |
| order_payments | order_id + payment_sequential | 0 | 0 |
| order_reviews | review_id + order_id | 0 | 0 |
| product_category_name_translation | product_category_name | 0 | 0 |

All tested candidate keys passed the duplicate and empty value checks.

### 4.1 Special Observation: order_reviews

The `review_id` column is not unique.

Initial validation results:

- Total rows: 99,224
- Unique review IDs: 98,410
- Duplicated identifier groups: 789
- Additional rows associated with repeated identifiers: 814

Further validation:

- Unique `(review_id, order_id)` combinations: 99,224
- Duplicate composite keys: 0
- Exact duplicate rows: 0

**Conclusion:**

The `review_id` column alone cannot be used as a primary key.

The proposed primary key is:

`(review_id, order_id)`

---

## 5. Foreign Key Validation

Foreign key validation was performed by checking whether referenced values exist in their corresponding tables.

| Source | Target | Total References | Missing References |
|---|---|---:|---:|
| orders.customer_id | customers.customer_id | 99,441 | 0 |
| order_items.order_id | orders.order_id | 112,650 | 0 |
| order_items.product_id | products.product_id | 112,650 | 0 |
| order_items.seller_id | sellers.seller_id | 112,650 | 0 |
| order_payments.order_id | orders.order_id | 103,886 | 0 |
| order_reviews.order_id | orders.order_id | 99,224 | 0 |
| products.product_category_name | product_category_name_translation.product_category_name | 32,341 | 13 |
| customers.customer_zip_code_prefix | geolocation.geolocation_zip_code_prefix | 99,441 | 278 |
| sellers.seller_zip_code_prefix | geolocation.geolocation_zip_code_prefix | 3,095 | 7 |

**Note:** The category validation excludes empty category values. ZIP code checks are lookup checks against the geolocation reference data, not proof of a conventional one-to-one foreign key relationship.

### 5.1 Confirmed Relationships

The following relationships passed validation with zero missing references:

- orders → customers
- order_items → orders
- order_items → products
- order_items → sellers
- order_payments → orders
- order_reviews → orders

### 5.2 Relationships Requiring Investigation

The following relationships contain missing references:

- products → product_category_name_translation
- customers → geolocation
- sellers → geolocation

These findings require additional investigation before designing final analytical models.

---

## 6. Data Quality Findings

Initial structural and referential integrity checks identified the following issues.

### 6.1 Product Categories

Two distinct product categories are missing from the English translation table:

- `pc_gamer`
- `portateis_cozinha_e_preparadores_de_alimentos`

Additionally:

- 610 product records have an empty `product_category_name`.
- 13 non-empty category references are missing from the translation table.

**Impact:**

Some products cannot be assigned an English category name using the available translation table.

The original product records should be preserved.

### 6.2 Customer Geolocation

The initial foreign key check found:

- 278 customer records referencing ZIP prefixes absent from the geolocation table.
- 157 unique missing ZIP prefixes.

**Impact:**

Some customer records cannot be matched to geographical coordinates using the available geolocation dataset.

### 6.3 Seller Geolocation

The initial foreign key check found:

- 7 seller records referencing ZIP prefixes absent from the geolocation table.
- 7 unique missing ZIP prefixes.

**Impact:**

Some seller records cannot be matched to geographical coordinates.

### 6.4 Review Identifiers

The `review_id` column contains repeated identifiers.

However, the composite key `(review_id, order_id)` is unique across all records.

**Impact:**

The review table requires a composite key rather than a single-column review identifier.

### 6.5 Geolocation Table

The geolocation table contains 1,000,163 rows.

ZIP code prefixes may appear in multiple records.

**Impact:**

A direct join between customers or sellers and geolocation may multiply rows.

The geolocation table requires further profiling and an appropriate strategy for matching ZIP prefixes.

---

## 7. Preliminary Data Model

The initial relationship structure is:

### Customer and Order

- customers.customer_id → orders.customer_id

### Order and Items

- orders.order_id → order_items.order_id

### Items and Products

- products.product_id → order_items.product_id

### Items and Sellers

- sellers.seller_id → order_items.seller_id

### Order and Payments

- orders.order_id → order_payments.order_id

### Order and Reviews

- orders.order_id → order_reviews.order_id

### Products and Categories

- products.product_category_name → product_category_name_translation.product_category_name

### Customer and Geolocation

- customers.customer_zip_code_prefix → geolocation.geolocation_zip_code_prefix

### Seller and Geolocation

- sellers.seller_zip_code_prefix → geolocation.geolocation_zip_code_prefix

**Important modeling considerations:**

- Orders and order items have different grains.
- Orders and payments have different grains.
- Review identifiers are not unique on their own.
- Geolocation ZIP prefixes are not established as unique.
- Missing category translations and ZIP prefix matches must be handled explicitly.

This is a preliminary logical relationship map. Final physical database constraints will be defined after further profiling.

---

## 8. Business Analytics Coverage

Based on the available tables and columns, the dataset supports the following analytical areas.

| Analytical Area | Supporting Tables | Initial Assessment |
|---|---|---|
| Sales and GMV | orders, order_items, order_payments | Supported |
| Customer Analytics | customers, orders | Supported |
| Seller Analytics | sellers, orders, order_items | Supported |
| Product Analytics | products, order_items | Supported |
| Category Analytics | products, order_items, category_translation | Supported with limitations |
| Delivery Analytics | orders, order_items | Supported |
| Customer Reviews | order_reviews | Supported |
| Marketing Analytics | No campaign or advertising tables | Not supported |
| Marketplace Commission Revenue | No commission data | Not supported |
| Operating Expenses | No expense data | Not supported |

The dataset can support the main operational and commercial analytics objectives of MarketS, but some originally planned KPIs require additional data sources.

---

## 9. Next Steps

The following activities remain for subsequent project stages:

1. Perform detailed data profiling for all nine tables.
2. Analyze missing values across all columns.
3. Inspect numerical ranges and categorical distributions.
4. Investigate duplicate ZIP code prefixes in geolocation.
5. Examine order statuses and delivery date completeness.
6. Define data cleaning and transformation rules.
7. Prepare the data loading strategy for PostgreSQL.

**Current Status:** Initial Data Inventory completed. Detailed Data Profiling and data quality analysis are the next steps.