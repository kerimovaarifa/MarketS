
from pathlib import Path

import pandas as pd


# ============================================================
# PATHS
# ============================================================

ROOT_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = ROOT_DIR / "data" / "raw"
DOCS_DIR = ROOT_DIR / "docs"

DOCS_DIR.mkdir(exist_ok=True)

REPORT_PATH = DOCS_DIR / "data_quality_issue_log.md"


# ============================================================
# LOAD DATA
# ============================================================

print("Loading datasets...")

tables = {
    name: pd.read_csv(RAW_DIR / filename, dtype=str)
    for name, filename in {
        "customers": "olist_customers_dataset.csv",
        "geolocation": "olist_geolocation_dataset.csv",
        "orders": "olist_orders_dataset.csv",
        "order_items": "olist_order_items_dataset.csv",
        "order_payments": "olist_order_payments_dataset.csv",
        "order_reviews": "olist_order_reviews_dataset.csv",
        "products": "olist_products_dataset.csv",
        "sellers": "olist_sellers_dataset.csv",
        "category_translation": "product_category_name_translation.csv",
    }.items()
}

for name, df in tables.items():
    print(f"Loaded {name}: {len(df):,} rows")


# ============================================================
# PREPARE DATA
# ============================================================

orders = tables["orders"]
order_items = tables["order_items"]
order_payments = tables["order_payments"]
order_reviews = tables["order_reviews"]
products = tables["products"]
customers = tables["customers"]
sellers = tables["sellers"]
geolocation = tables["geolocation"]
category_translation = tables["category_translation"]

issues = []
date_investigation = []


def add_issue(table, field, issue_type, count):
    if count > 0:
        issues.append({
            "table": table,
            "field": field,
            "issue_type": issue_type,
            "count": int(count),
        })


def to_numeric(series):
    return pd.to_numeric(series, errors="coerce")


# ============================================================
# 1. NEGATIVE NUMERIC VALUES
# ============================================================

print("\nChecking negative numeric values...")

numeric_checks = {
    "order_items": {
        "price": order_items,
        "freight_value": order_items,
    },
    "order_payments": {
        "payment_value": order_payments,
        "payment_installments": order_payments,
    },
    "products": {
        "product_weight_g": products,
        "product_length_cm": products,
        "product_height_cm": products,
        "product_width_cm": products,
    },
}

for table_name, columns in numeric_checks.items():
    for column, df in columns.items():
        values = to_numeric(df[column])
        count = (values < 0).sum()

        add_issue(
            table_name,
            column,
            "Negative numeric value",
            count,
        )


# ============================================================
# 2. REVIEW SCORE VALIDATION
# ============================================================

print("Checking review scores...")

review_scores = to_numeric(order_reviews["review_score"])

invalid_scores = (
    (review_scores < 1) |
    (review_scores > 5)
).sum()

add_issue(
    "order_reviews",
    "review_score",
    "Review score outside range 1-5",
    invalid_scores,
)


# ============================================================
# 3. ORDER STATUS VALIDATION
# ============================================================

print("Checking order statuses...")

valid_statuses = {
    "created",
    "approved",
    "invoiced",
    "processing",
    "shipped",
    "delivered",
    "canceled",
    "unavailable",
}

invalid_statuses = (
    ~orders["order_status"].isin(valid_statuses)
).sum()

add_issue(
    "orders",
    "order_status",
    "Invalid order status",
    invalid_statuses,
)


# ============================================================
# 4. DATE CONSISTENCY
# ============================================================

print("Checking date consistency...")

date_columns = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date",
]

for column in date_columns:
    orders[column] = pd.to_datetime(
        orders[column],
        errors="coerce",
    )

purchase = orders["order_purchase_timestamp"]
approved = orders["order_approved_at"]
carrier = orders["order_delivered_carrier_date"]
delivered = orders["order_delivered_customer_date"]
estimated = orders["order_estimated_delivery_date"]


date_rules = [
    (
        "order_approved_at",
        "Approval before purchase",
        approved < purchase,
    ),
    (
        "order_delivered_carrier_date",
        "Carrier handover before order approval",
        carrier < approved,
    ),
    (
        "order_delivered_customer_date",
        "Customer delivery before carrier handover",
        delivered < carrier,
    ),
    (
        "order_delivered_customer_date",
        "Customer delivery before purchase",
        delivered < purchase,
    ),
    (
        "order_estimated_delivery_date",
        "Estimated delivery before purchase",
        estimated < purchase,
    ),
]

for field, issue_type, condition in date_rules:
    count = condition.sum()

    add_issue(
        "orders",
        field,
        issue_type,
        count,
    )


# ============================================================
# 5. DATE VIOLATION INVESTIGATION
# ============================================================

print("Investigating date violations...")

approval_carrier_diff = (
    approved - carrier
).dt.total_seconds() / 3600

carrier_delivery_diff = (
    carrier - delivered
).dt.total_seconds() / 3600

date_groups = [
    (
        "Carrier handover before approval",
        approval_carrier_diff,
        carrier < approved,
    ),
    (
        "Customer delivery before carrier handover",
        carrier_delivery_diff,
        delivered < carrier,
    ),
]

for title, differences, condition in date_groups:
    selected = differences[condition].dropna()

    if len(selected) == 0:
        continue

    stats = selected.describe()

    date_investigation.append({
        "title": title,
        "count": len(selected),
        "mean": stats["mean"],
        "median": stats["50%"],
        "max": stats["max"],
    })


# ============================================================
# 6. FOREIGN KEY INTEGRITY
# ============================================================

print("Checking foreign key integrity...")


def check_foreign_key(
    child_table,
    child_column,
    parent_table,
    parent_column,
    description,
):
    child = tables[child_table][child_column]
    parent = tables[parent_table][parent_column]

    # Exclude null values: missing values are checked separately.
    child_values = child.dropna()
    child_values = child_values[child_values != ""]

    parent_values = set(
        parent.dropna().loc[lambda x: x != ""]
    )

    orphan_mask = ~child_values.isin(parent_values)
    orphan_count = orphan_mask.sum()

    add_issue(
        child_table,
        child_column,
        f"Orphan foreign key: {description}",
        orphan_count,
    )

    print(
        f"{child_table}.{child_column} -> "
        f"{parent_table}.{parent_column}: "
        f"{orphan_count:,} orphan records"
    )

    return int(orphan_count)


# Main business relationships

check_foreign_key(
    "orders",
    "customer_id",
    "customers",
    "customer_id",
    "orders -> customers",
)

check_foreign_key(
    "order_items",
    "order_id",
    "orders",
    "order_id",
    "order_items -> orders",
)

check_foreign_key(
    "order_items",
    "product_id",
    "products",
    "product_id",
    "order_items -> products",
)

check_foreign_key(
    "order_items",
    "seller_id",
    "sellers",
    "seller_id",
    "order_items -> sellers",
)

check_foreign_key(
    "order_payments",
    "order_id",
    "orders",
    "order_id",
    "order_payments -> orders",
)

check_foreign_key(
    "order_reviews",
    "order_id",
    "orders",
    "order_id",
    "order_reviews -> orders",
)


# Product category translation relationship

check_foreign_key(
    "products",
    "product_category_name",
    "category_translation",
    "product_category_name",
    "products -> category_translation",
)


# Geographic relationships

check_foreign_key(
    "customers",
    "customer_zip_code_prefix",
    "geolocation",
    "geolocation_zip_code_prefix",
    "customers -> geolocation",
)

check_foreign_key(
    "sellers",
    "seller_zip_code_prefix",
    "geolocation",
    "geolocation_zip_code_prefix",
    "sellers -> geolocation",
)


# ============================================================
# 7. BUILD REPORT
# ============================================================

print("\nBuilding quality report...")

total_issue_records = sum(
    issue["count"] for issue in issues
)

report = [
    "# Data Quality Issue Log",
    "",
    "## 1. Overview",
    "",
    f"- Total issue records: **{total_issue_records:,}**",
    f"- Issue categories with non-zero counts: **{len(issues)}**",
    "",
    "The report identifies data quality problems. "
    "Raw source data has not been modified.",
    "",
    "## 2. Issue Summary",
    "",
]

if issues:
    issue_df = pd.DataFrame(issues)

    report.append(
        issue_df.to_markdown(index=False)
    )
else:
    report.append("No issues detected.")

report.extend([
    "",
    "## 3. Date Violation Investigation",
    "",
])

if date_investigation:
    report.append(
        "| Violation | Count | Mean difference (hours) "
        "| Median difference (hours) | Maximum difference (hours) |"
    )
    report.append(
        "|---|---:|---:|---:|---:|"
    )

    for item in date_investigation:
        report.append(
            f"| {item['title']} "
            f"| {item['count']:,} "
            f"| {item['mean']:.2f} "
            f"| {item['median']:.2f} "
            f"| {item['max']:.2f} |"
        )
else:
    report.append("No date violations detected.")

report.extend([
    "",
    "### Interpretation",
    "",
    "Date violations indicate inconsistent event chronology. "
    "They do not, by themselves, establish the cause of the problem.",
    "",
    "## 4. Foreign Key Integrity",
    "",
    "Foreign key checks compare child-table references "
    "against values in the corresponding parent table.",
    "",
    "Null and empty references are excluded from orphan counts. "
    "They are treated separately as missing-value issues.",
    "",
    "## 5. Data Handling",
    "",
    "- No source CSV files were modified.",
    "- No values were automatically corrected.",
    "- All detected issues require further investigation "
    "before any transformation.",
    "",
])

REPORT_PATH.write_text(
    "\n".join(report),
    encoding="utf-8",
)

print("\n" + "=" * 60)
print("DATA QUALITY CHECKS COMPLETED")
print(f"Total issue records: {total_issue_records:,}")
print(f"Report saved to: {REPORT_PATH}")
print("=" * 60)
