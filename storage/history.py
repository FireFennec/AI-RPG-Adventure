from config import HISTORY_FILE
from storage.json_storage import load_json, save_json


def load_history() -> list:
    return load_json(HISTORY_FILE, [])


def save_history(history: list) -> None:
    save_json(HISTORY_FILE, history)