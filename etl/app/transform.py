import pandas as pd


def transform_products(df: pd.DataFrame) -> pd.DataFrame:
    cleaned = df.copy()

    cleaned = cleaned.rename(columns={
        "id": "product_id",
        "title": "product_name",
        "price": "product_price",
        "category": "product_category"
    })

    cleaned["product_price"] = cleaned["product_price"].astype(float)
    cleaned["product_category"] = cleaned["product_category"].str.strip().str.lower()

    return cleaned[["product_id", "product_name", "product_price", "product_category"]]