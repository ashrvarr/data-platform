from pathlib import Path
from datetime import datetime
import json


def save_raw_snapshot(data: list, folder: str = "data/raw") -> str:
    Path(folder).mkdir(parents=True, exist_ok=True)

    timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
    filepath = Path(folder) / f"products_{timestamp}.json"

    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    return str(filepath)