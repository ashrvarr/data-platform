import requests
import pandas as pd
from app.utils import save_raw_snapshot


def extract_products():
    url = "https://fakestoreapi.com/products"
    response = requests.get(url, timeout=30)
    response.raise_for_status()
    data = response.json()

    snapshot_path = save_raw_snapshot(data)
    print(f"Saved raw snapshot to {snapshot_path}")

    return pd.DataFrame(data)