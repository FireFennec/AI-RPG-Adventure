import json
import os

HISTORY_FILE = "history.json"


def load_history() -> list:
    if not os.path.isfile(HISTORY_FILE):
        return []

    with open(HISTORY_FILE, "r", encoding="utf-8") as read_file:
        return json.load(read_file)


def save_history(history: list) -> None:
    with open(HISTORY_FILE, "w", encoding="utf-8") as write_file:
        json.dump(history, write_file, indent=4, ensure_ascii=False)