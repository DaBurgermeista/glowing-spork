# src/storage.py
import json
from pathlib import Path

# Resolves to: project_root/data/data.json regardless of working directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = PROJECT_ROOT / "data" / "data.json"

DEFAULT_DATA = [
    {"name": "Iron Ore", "have": 12, "need": 50},
]

def load_data() -> list[dict]:
    if not DATA_FILE.exists():
        save_data(DEFAULT_DATA)
        return DEFAULT_DATA.copy()

    with DATA_FILE.open("r", encoding="utf-8") as f:
        return json.load(f)

def save_data(data: list[dict]) -> None:
    with DATA_FILE.open("w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)