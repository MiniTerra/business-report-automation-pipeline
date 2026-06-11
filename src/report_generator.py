import pandas as pd
from pathlib import Path


def analyze_sales(df: pd.DataFrame):
    start_date = df["date"].min()
    end_date = df["date"].max()

    total_revenue = df["revenue"].sum()
    total_orders = len(df)
    average_order_value = df["revenue"].mean()

    revenue_by_product = df.groupby("product")["revenue"].sum().sort_values(ascending=False)
    revenue_by_store = df.groupby("store")["revenue"].sum().sort_values(ascending=False)
    revenue_by_category = df.groupby("category")["revenue"].sum().sort_values(ascending=False)
    revenue_by_payment_method = df.groupby("payment_method")["revenue"].sum().sort_values(ascending=False)

    best_product = revenue_by_product.index[0]
    best_product_revenue = revenue_by_product.iloc[0]

    best_store = revenue_by_store.index[0]
    best_store_revenue = revenue_by_store.iloc[0]

    best_category = revenue_by_category.index[0]
    best_category_revenue = revenue_by_category.iloc[0]

    best_payment_method = revenue_by_payment_method.index[0]
    best_payment_method_revenue = revenue_by_payment_method.iloc[0]

    return {
        "start_date": start_date,
        "end_date": end_date,

        "total_revenue": total_revenue,
        "total_orders": total_orders,
        "average_order_value": average_order_value,

        "revenue_by_product": revenue_by_product,
        "revenue_by_store": revenue_by_store,
        "revenue_by_category": revenue_by_category,
        "revenue_by_payment_method": revenue_by_payment_method,

        "best_product": best_product,
        "best_product_revenue": best_product_revenue,

        "best_store": best_store,
        "best_store_revenue": best_store_revenue,

        "best_category": best_category,
        "best_category_revenue": best_category_revenue,

        "best_payment_method": best_payment_method,
        "best_payment_method_revenue": best_payment_method_revenue
    }


def generate_summary_report(results, invalid_rows_count):
    
    report = f"""
BUSINESS SALES REPORT
=====================

Date range: {results["start_date"].date()} to {results["end_date"].date()}

Total orders: {results["total_orders"]}
Invalid rows removed: {invalid_rows_count}
Total revenue: ${results["total_revenue"]:,.2f}
Average order value: ${results["average_order_value"]:,.2f}

Best product: {results["best_product"]} - ${results["best_product_revenue"]:,.2f}
Best store: {results["best_store"]} - ${results["best_store_revenue"]:,.2f}
Best category: {results["best_category"]} - ${results["best_category_revenue"]:,.2f}
Best payment method: {results["best_payment_method"]} - ${results["best_payment_method_revenue"]:,.2f}
"""
    
    return report.strip()


def save_summary_report(report):
    Path("data/output").mkdir(parents=True, exist_ok=True)

    with open("data/output/summary_report.txt", "w", encoding="utf-8") as file:
        file.write(report)


def save_csv_reports(results):
    Path("data/output").mkdir(parents=True, exist_ok=True)

    results["revenue_by_product"].to_csv("data/output/product_performance.csv")
    results["revenue_by_store"].to_csv("data/output/store_performance.csv")
    results["revenue_by_category"].to_csv("data/output/category_performance.csv")
    results["revenue_by_payment_method"].to_csv("data/output/payment_method_performance.csv")


def save_validation_errors(invalid_rows_df):
    Path("data/output").mkdir(parents=True, exist_ok=True)

    invalid_rows_df.to_csv("data/output/validation_errors.csv", index=False)


def save_duplicate_orders(duplicate_orders_df):
    Path("data/output").mkdir(parents=True, exist_ok=True)

    duplicate_orders_df.to_csv("data/output/duplicate_orders.csv", index=False)