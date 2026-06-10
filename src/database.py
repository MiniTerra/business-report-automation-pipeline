import sqlite3
import pandas as pd
from pathlib import Path

def save_to_database(df: pd.DataFrame, db_path: str) -> None:
    Path("data/database").mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(db_path) as conn:
        df.to_sql("sales", conn, if_exists="replace", index=False)