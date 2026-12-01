# Data Quality Issue Log

## 1. Overview

- Total issue records: **1,680**
- Issue categories with non-zero counts: **5**

The report identifies data quality problems. Raw source data has not been modified.

## 2. Issue Summary

| table     | field                         | issue_type                                           |   count |
|:----------|:------------------------------|:-----------------------------------------------------|--------:|
| orders    | order_delivered_carrier_date  | Carrier handover before order approval               |    1359 |
| orders    | order_delivered_customer_date | Customer delivery before carrier handover            |      23 |
| products  | product_category_name         | Orphan foreign key: products -> category_translation |      13 |
| customers | customer_zip_code_prefix      | Orphan foreign key: customers -> geolocation         |     278 |
| sellers   | seller_zip_code_prefix        | Orphan foreign key: sellers -> geolocation           |       7 |

## 3. Date Violation Investigation

| Violation | Count | Mean difference (hours) | Median difference (hours) | Maximum difference (hours) |
|---|---:|---:|---:|---:|
| Carrier handover before approval | 1,359 | 24.75 | 17.17 | 4109.26 |
| Customer delivery before carrier handover | 23 | 78.46 | 39.86 | 386.31 |

### Interpretation

Date violations indicate inconsistent event chronology. They do not, by themselves, establish the cause of the problem.

## 4. Foreign Key Integrity

Foreign key checks compare child-table references against values in the corresponding parent table.

Null and empty references are excluded from orphan counts. They are treated separately as missing-value issues.

## 5. Data Handling

- No source CSV files were modified.
- No values were automatically corrected.
- All detected issues require further investigation before any transformation.
