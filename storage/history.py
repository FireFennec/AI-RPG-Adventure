from openai.types.responses import EasyInputMessageParam

from config import HISTORY_FILE
from storage.json_storage import load_json, save_json


def load_history() -> list[EasyInputMessageParam]:
    raw_history = load_json(HISTORY_FILE, [])
    history: list[EasyInputMessageParam] = []

    for entry in raw_history:
        if not isinstance(entry, dict):
            raise ValueError("Invalid history entry.")

        role = entry.get("role")
        content = entry.get("content")

        if role not in ("user", "assistant"):
            raise ValueError("Invalid message role.")

        if not isinstance(content, str):
            raise ValueError("Invalid message content.")

        history.append({
            "role": role,
            "content": content
        })

    return history


def save_history(history: list[EasyInputMessageParam]) -> None:
    save_json(HISTORY_FILE, history)