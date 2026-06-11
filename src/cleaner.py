import pandas as pd

def clean_sales_data(df: pd.DataFrame):
    required_columns = ['order_id', 'date', 'store', 'product', 'category', 'quantity', 'unit_price', 'payment_method', 'source_file']

    missing_columns = [col for col in required_columns if col not in df.columns]

    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")
    
    df = df.copy()

    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
    df["unit_price"] = pd.to_numeric(df["unit_price"], errors="coerce")
    
    duplicate_orders_df = df[df.duplicated(subset=["order_id"], keep=False)].copy()
    df = df.drop_duplicates(subset=["order_id"], keep="first")

    valid_mask = (
        df["order_id"].notna()
        & df["date"].notna()
        & df["store"].notna()
        & df["product"].notna()
        & df["category"].notna()
        & df["quantity"].notna()
        & df["unit_price"].notna()
        & df["payment_method"].notna()
        & df["source_file"].notna()
        & (df["quantity"] > 0)
        & (df["unit_price"] > 0)
    )
    
    clean_df = df[valid_mask].copy()
    invalid_rows_df = df[~valid_mask].copy()

    clean_df["revenue"] = clean_df["quantity"] * clean_df["unit_price"]

    invalid_rows_count = len(invalid_rows_df)

    return clean_df, duplicate_orders_df, invalid_rows_df, invalid_rows_count