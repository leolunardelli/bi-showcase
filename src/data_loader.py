"""Data loader — load, validate, and clean the Superstore dataset."""

import pandas as pd
from pathlib import Path

DATA_DIR = Path(__file__).parent.parent / "data"
RAW_FILE = DATA_DIR / "raw" / "superstore.csv"
CLEAN_FILE = DATA_DIR / "processed" / "superstore_clean.csv"


def load_raw_data() -> pd.DataFrame:
    """Load the raw Superstore CSV file."""
    if not RAW_FILE.exists():
        raise FileNotFoundError(
            f"Dataset not found at {RAW_FILE}. "
            "Download it from https://www.kaggle.com/datasets/vivek468/superstore-dataset-final"
        )
    df = pd.read_csv(RAW_FILE, encoding="latin-1")
    return df


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Clean and standardize the dataset."""
    # Standardize column names
    df.columns = [col.strip().lower().replace(" ", "_").replace("-", "_") for col in df.columns]

    # Parse dates
    date_cols = [c for c in df.columns if "date" in c]
    for col in date_cols:
        df[col] = pd.to_datetime(df[col], errors="coerce")

    # Drop duplicates
    df = df.drop_duplicates(subset=["row_id"] if "row_id" in df.columns else None)

    # Drop rows with null sales
    df = df.dropna(subset=["sales"])

    # Add derived columns
    if "sales" in df.columns and "profit" in df.columns:
        df["profit_margin"] = (df["profit"] / df["sales"] * 100).round(2)

    if "order_date" in df.columns:
        df["year"] = df["order_date"].dt.year
        df["month"] = df["order_date"].dt.month
        df["year_month"] = df["order_date"].dt.to_period("M").astype(str)

    return df


def load_clean_data() -> pd.DataFrame:
    """Load cleaned data — if processed file exists, use it; otherwise clean raw."""
    if CLEAN_FILE.exists():
        return pd.read_csv(CLEAN_FILE, parse_dates=["order_date", "ship_date"])

    df = load_raw_data()
    df = clean_data(df)

    # Save processed version
    CLEAN_FILE.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(CLEAN_FILE, index=False)

    return df


if __name__ == "__main__":
    df = load_clean_data()
    print(f"Loaded {len(df)} rows, {len(df.columns)} columns")
    print(f"Date range: {df['order_date'].min()} to {df['order_date'].max()}")
    print(f"\nColumns: {list(df.columns)}")
    print(f"\nSample:\n{df.head()}")
