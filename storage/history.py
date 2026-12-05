import json
from config import HISTORY_FILE


def load_history() -> list:
    if not HISTORY_FILE.is_file():
        return []

    with HISTORY_FILE.open("r", encoding="utf-8") as read_file:
        return json.load(read_file)


def save_history(history: list) -> None:
    with HISTORY_FILE.open("w", encoding="utf-8") as write_file:
        json.dump(history, write_file, indent=4, ensure_ascii=False)