
from pathlib import Path
import pandas as pd

# ============================================================
# 1. PROJECT CONFIGURATION
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
DOCS_DIR = BASE_DIR / "docs"
OUTPUT_FILE = DOCS_DIR / "data_profiling.md"

DOCS_DIR.mkdir(parents=True, exist_ok=True)

FILES = {
    "customers": "olist_customers_dataset.csv",
    "geolocation": "olist_geolocation_dataset.csv",
    "orders": "olist_orders_dataset.csv",
    "order_items": "olist_order_items_dataset.csv",
    "order_payments": "olist_order_payments_dataset.csv",
    "order_reviews": "olist_order_reviews_dataset.csv",
    "products": "olist_products_dataset.csv",
    "sellers": "olist_sellers_dataset.csv",
    "category_translation": "product_category_name_translation.csv",
}

# ============================================================
# 2. LOAD DATASETS
# ============================================================

print("Loading datasets...")

data = {}

for name, filename in FILES.items():
    file_path = RAW_DIR / filename

    if not file_path.exists():
        raise FileNotFoundError(f"Dataset not found: {file_path}")

    data[name] = pd.read_csv(file_path)

    print(f"Loaded {name}: {len(data[name]):,} rows")

report = []


def add(text=""):
    report.append(str(text))


def section(title):
    add()
    add(f"## {title}")
    add()


# ============================================================
# 3. REPORT HEADER
# ============================================================

add("# MarketS — Data Profiling Report")
add()
add("**Project:** MarketS")
add("**Dataset:** Olist Brazilian E-Commerce Public Dataset")
add("**Analysis:** Day 8 — Data Profiling")
add(f"**Pandas version:** {pd.__version__}")
add()
add("---")


# ============================================================
# 4. DATASET OVERVIEW
# ============================================================

section("1. Dataset Overview")

add("| Table | Rows | Columns |")
add("|---|---:|---:|")

for name, df in data.items():
    add(f"| {name} | {len(df):,} | {len(df.columns)} |")


# ============================================================
# 5. MISSING VALUES ANALYSIS
# ============================================================

section("2. Missing Values Analysis")

for name, df in data.items():
    missing = df.isna().sum()
    missing = missing[missing > 0]

    add(f"### {name}")
    add()

    if missing.empty:
        add("No missing values detected.")
    else:
        add("| Column | Missing values | Missing % |")
        add("|---|---:|---:|")

        for column, count in missing.items():
            percentage = count / len(df) * 100

            add(
                f"| {column} | {count:,} | "
                f"{percentage:.2f}% |"
            )

    add()


# ============================================================
# 6. PRODUCT MISSINGNESS PATTERNS
# ============================================================

section("3. Product Missingness Patterns")

product_fields = [
    "product_category_name",
    "product_name_lenght",
    "product_description_lenght",
    "product_photos_qty",
    "product_weight_g",
    "product_length_cm",
    "product_height_cm",
    "product_width_cm",
]

products = data["products"]

patterns = (
    products[product_fields]
    .isna()
    .apply(
        lambda row: ", ".join(row.index[row].tolist())
        or "No missing values",
        axis=1
    )
    .value_counts()
)

add("| Missing fields pattern | Products |")
add("|---|---:|")

for pattern, count in patterns.items():
    add(f"| {pattern} | {count:,} |")


# ============================================================
# 7. MISSING ORDER DATES BY STATUS
# ============================================================

section("4. Missing Order Dates by Status")

orders = data["orders"]

date_columns = [
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
]

status_stats = (
    orders.groupby("order_status")[date_columns]
    .agg(lambda column: column.isna().sum())
)

status_stats.insert(
    0,
    "total_orders",
    orders.groupby("order_status").size()
)

add(
    "| Status | Total | Missing approved | "
    "Missing carrier | Missing delivered |"
)
add("|---|---:|---:|---:|---:|")

for status, row in status_stats.iterrows():
    add(
        f"| {status} | {row['total_orders']:,} | "
        f"{row['order_approved_at']:,} | "
        f"{row['order_delivered_carrier_date']:,} | "
        f"{row['order_delivered_customer_date']:,} |"
    )


# ============================================================
# 8. DUPLICATE ANALYSIS
# ============================================================

section("5. Duplicate Analysis")

add(
    "| Table | Rows | Duplicate groups | "
    "Additional duplicate rows |"
)
add("|---|---:|---:|---:|")

for name, df in data.items():
    duplicate_mask = df.duplicated(keep=False)

    duplicate_groups = (
        df.loc[duplicate_mask]
        .drop_duplicates()
        .shape[0]
    )

    additional_rows = df.duplicated().sum()

    add(
        f"| {name} | {len(df):,} | "
        f"{duplicate_groups:,} | {additional_rows:,} |"
    )


# ============================================================
# 9. GEOLOCATION ANALYSIS
# ============================================================

section("6. Geolocation Analysis")

geo = data["geolocation"]

zip_counts = geo["geolocation_zip_code_prefix"].value_counts()

coordinate_counts = geo.groupby(
    ["geolocation_lat", "geolocation_lng"]
).size()

zip_coordinate_counts = geo.groupby(
    [
        "geolocation_zip_code_prefix",
        "geolocation_lat",
        "geolocation_lng",
    ]
).size()

add(f"- Total rows: {len(geo):,}")
add(
    f"- Unique ZIP codes: "
    f"{geo['geolocation_zip_code_prefix'].nunique():,}"
)
add(
    f"- ZIP codes with multiple rows: "
    f"{(zip_counts > 1).sum():,}"
)
add(
    f"- Unique coordinates: "
    f"{len(coordinate_counts):,}"
)
add(
    f"- Duplicate coordinate groups: "
    f"{(coordinate_counts > 1).sum():,}"
)
add(
    f"- Duplicate ZIP + coordinate groups: "
    f"{(zip_coordinate_counts > 1).sum():,}"
)


# ============================================================
# 10. DATE RANGE ANALYSIS
# ============================================================

section("7. Date Range Analysis")

date_columns_by_table = {
    "orders": [
        "order_purchase_timestamp",
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date",
        "order_estimated_delivery_date",
    ],
    "order_items": [
        "shipping_limit_date",
    ],
    "order_reviews": [
        "review_creation_date",
        "review_answer_timestamp",
    ],
}

add(
    "| Table | Column | Minimum date | "
    "Maximum date | Valid dates |"
)
add("|---|---|---|---|---:|")

for table, columns in date_columns_by_table.items():
    for column in columns:
        dates = pd.to_datetime(
            data[table][column],
            errors="coerce"
        ).dropna()

        if dates.empty:
            continue

        add(
            f"| {table} | {column} | "
            f"{dates.min()} | {dates.max()} | "
            f"{len(dates):,} |"
        )


# ============================================================
# 11. NUMERIC DISTRIBUTIONS AND OUTLIERS
# ============================================================

section("8. Numeric Distributions and Outliers")

numeric_columns = {
    "order_items": [
        "price",
        "freight_value",
    ],
    "order_payments": [
        "payment_value",
        "payment_installments",
    ],
    "order_reviews": [
        "review_score",
    ],
    "products": [
        "product_name_lenght",
        "product_description_lenght",
        "product_photos_qty",
        "product_weight_g",
        "product_length_cm",
        "product_height_cm",
        "product_width_cm",
    ],
}

add(
    "| Table | Field | Count | Min | Q1 | Median | "
    "Mean | Q3 | Max | IQR outliers |"
)
add("|---|---|---:|---:|---:|---:|---:|---:|---:|---:|")

for table, columns in numeric_columns.items():
    for column in columns:
        values = pd.to_numeric(
            data[table][column],
            errors="coerce"
        ).dropna()

        if values.empty:
            continue

        q1 = values.quantile(0.25)
        median = values.median()
        q3 = values.quantile(0.75)
        iqr = q3 - q1

        lower_bound = q1 - 1.5 * iqr
        upper_bound = q3 + 1.5 * iqr

        outliers = (
            (values < lower_bound)
            | (values > upper_bound)
        ).sum()

        add(
            f"| {table} | {column} | "
            f"{len(values):,} | "
            f"{values.min():.2f} | "
            f"{q1:.2f} | "
            f"{median:.2f} | "
            f"{values.mean():.2f} | "
            f"{q3:.2f} | "
            f"{values.max():.2f} | "
            f"{outliers:,} |"
        )


# ============================================================
# 12. ZERO VALUES ANALYSIS
# ============================================================

section("9. Zero Values Analysis")

zero_columns = {
    "order_items": [
        "price",
        "freight_value",
    ],
    "order_payments": [
        "payment_value",
        "payment_installments",
    ],
    "products": [
        "product_weight_g",
        "product_length_cm",
        "product_height_cm",
        "product_width_cm",
    ],
}

add("| Table | Field | Zero values |")
add("|---|---|---:|")

for table, columns in zero_columns.items():
    for column in columns:
        values = pd.to_numeric(
            data[table][column],
            errors="coerce"
        )

        zero_count = (values == 0).sum()

        add(
            f"| {table} | {column} | "
            f"{zero_count:,} |"
        )


# ============================================================
# 13. PRELIMINARY OBSERVATIONS
# ============================================================

section("10. Preliminary Observations")

add(
    "- The geolocation table contains repeated "
    "geographical records."
)
add(
    "- Product records contain several missingness patterns."
)
add(
    "- Missing order timestamps are associated "
    "with order statuses."
)
add(
    "- Numeric fields contain statistical outliers "
    "identified using the IQR method."
)
add(
    "- Statistical outliers are not automatically data errors."
)
add(
    "- Zero values require interpretation based on "
    "business context."
)
add(
    "- Potential logical inconsistencies require separate "
    "validation during Day 9."
)


# ============================================================
# 14. SAVE REPORT
# ============================================================

OUTPUT_FILE.write_text(
    "\n".join(report),
    encoding="utf-8"
)

print("\n" + "=" * 60)
print("PROFILING COMPLETED SUCCESSFULLY")
print(f"Report saved to: {OUTPUT_FILE}")
print("=" * 60)
