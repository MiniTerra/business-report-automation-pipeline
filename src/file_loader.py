import pandas as pd
import logging
from pathlib import Path

def load_sales_files(input_folder: Path) -> pd.DataFrame:
    csv_files = list(input_folder.glob("*.csv"))

    if not csv_files:
        raise FileNotFoundError(f"No CSV file was found in {input_folder}")

    dataframes = []

    for file in csv_files:
        df = pd.read_csv(file)
        df["source_file"] = file.name
        dataframes.append(df)
        logging.info(f"Loading: {file.name}")

    return pd.concat(dataframes, ignore_index=True)