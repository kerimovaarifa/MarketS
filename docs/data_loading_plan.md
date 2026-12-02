# Data Loading Plan

## 1. Purpose

This document defines the data loading strategy for the MarketS Marketplace Intelligence & Decision System project.

The purpose of the loading process is to transfer the source dataset into PostgreSQL in a controlled, repeatable, and traceable manner.

The loading process must preserve the original data and allow the project to be reproduced.

## 2. Data Source

The project uses the Olist Brazilian E-Commerce Public Dataset.

The dataset consists of 9 CSV files containing information about customers, orders, order items, payments, reviews, products, sellers, geolocation, and product category translations.

Source format: CSV  
Encoding: UTF-8  
Delimiter: comma  
Data location: `data/raw/`

The source dataset is historical and does not receive new records during this project.

## 3. Source File Structure

The source files are stored in the following directory:

```text
data/
└── raw/
    ├── olist_customers_dataset.csv
    ├── olist_geolocation_dataset.csv
    ├── olist_orders_dataset.csv
    ├── olist_order_items_dataset.csv
    ├── olist_order_payments_dataset.csv
    ├── olist_order_reviews_dataset.csv
    ├── olist_products_dataset.csv
    ├── olist_sellers_dataset.csv
    └── product_category_name_translation.csv
```

The original file names will be preserved during the initial loading stage.

## 4. Naming Conventions

The following naming conventions will be used for PostgreSQL objects:

- Table names: lowercase, snake_case.
- Column names: lowercase, snake_case.
- Schema names: lowercase.
- Table names will represent the business entities or source tables.

Examples:

- `orders`
- `customers`
- `products`
- `order_items`
- `order_payments`
- `order_reviews`
- `category_translation`

The raw tables will use names corresponding to their source files, without the `olist_` prefix.

## 5. Initial Load Strategy

The initial loading process will use a full load.

A full load means that all records from each source CSV file are transferred into the corresponding PostgreSQL raw table.

The initial load will include all available historical records.

The loading process must preserve the source data without applying business transformations.

## 6. Reload Strategy

The project will use a full refresh strategy for raw tables.

During a reload:

1. The existing raw table data will be replaced.
2. The source CSV file will be read again.
3. All source records will be loaded into the raw table.
4. The loaded row count will be compared with the source row count.

This strategy is suitable because the dataset is static and relatively small for a portfolio project.

The reload process must not append the same source records repeatedly.

## 7. Source Data Preservation

The original CSV files must remain unchanged.

The following rules apply:

- Source files will not be edited manually.
- Data cleaning will not be performed directly in the source files.
- Raw database tables will preserve the source values as closely as possible.
- Data transformations will be performed in separate database layers.

The `data/raw/` directory represents the original source data.

## 8. Loading Validation

After loading, the following checks must be performed:

- Compare source and target row counts.
- Verify that expected columns exist.
- Check that the loading process completed successfully.
- Verify primary key uniqueness where applicable.
- Confirm that source data has not been unintentionally duplicated.

The expected row counts are based on the completed Data Inventory.

## 9. Data Lineage

Data lineage describes the origin and movement of data through the project.

The expected data flow is:

```text
Olist Dataset
      |
      v
Original CSV Files
      |
      v
data/raw/
      |
      v
PostgreSQL Raw Layer
      |
      v
Staging Transformations
      |
      v
Analytics Models
      |
      v
Power BI Reports
```

The lineage information will help identify the source of analytical results and understand which transformations were applied.

## 10. Future Loading Improvements

The current strategy is designed for a static historical dataset.

For future projects involving continuously updated data, alternative loading strategies may be considered:

- Incremental loading
- Append loading
- Upsert loading

These strategies are outside the scope of the initial MarketS loading process.

## 11. Definition of Done

The Data Loading Plan is considered complete when:

- The source format and location are documented.
- Naming conventions are defined.
- The initial loading strategy is selected.
- The reload strategy is documented.
- Source data preservation rules are defined.
- Loading validation requirements are documented.
- Data lineage is described.
