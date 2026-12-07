# src/storage.py
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = PROJECT_ROOT / "data" / "data.json"

DEFAULT_DATA = [
    {"name": "Iron Ore", "have": 12, "need": 50},
]

def load_data() -> list[dict]:
    if not DATA_FILE.exists():
        save_data(DEFAULT_DATA)
        return DEFAULT_DATA.copy()

    content = DATA_FILE.read_text(encoding="utf-8").strip()
    if not content:
        # File exists, but is completely blank
        save_data(DEFAULT_DATA)
        return DEFAULT_DATA.copy()

    try:
        data = json.loads(content)
        # Ensure the top-level JSON structure is actually a list
        return data if isinstance(data, list) else []
    except json.JSONDecodeError:
        # File has broken/corrupted JSON syntax
        save_data(DEFAULT_DATA)
        return DEFAULT_DATA.copy()

def save_data(data: list[dict]) -> None:
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    with DATA_FILE.open("w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)
