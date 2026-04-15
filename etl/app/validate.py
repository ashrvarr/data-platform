import pandas as pd


def validate_raw_products(df: pd.DataFrame) -> None:
    if df.empty:
        raise ValueError("Extracted dataframe is empty")

    if df["id"].isnull().any():
        raise ValueError("Validation failed: product id contains nulls")

    if df["title"].isnull().any() or (df["title"].astype(str).str.strip() == "").any():
        raise ValueError("Validation failed: title contains null or empty values")

    if df["price"].isnull().any():
        raise ValueError("Validation failed: price contains nulls")

    if (df["price"] < 0).any():
        raise ValueError("Validation failed: price contains negative values")

    if df["category"].isnull().any() or (df["category"].astype(str).str.strip() == "").any():
        raise ValueError("Validation failed: category contains null or empty values")

    if df["id"].duplicated().any():
        raise ValueError("Validation failed: duplicate product ids found")