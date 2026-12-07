from config import ITEMS_FILE
from storage.json_storage import load_json


def load_items() -> list[dict]:
    items = load_json(ITEMS_FILE, [])

    if not items:
        raise ValueError("Item catalog is missing or empty.")

    return items


def get_item_by_id(item_id: int) -> dict | None:
    for item in load_items():
        if item["id"] == item_id:
            return item

    return None


def get_item_by_name(item_name: str) -> dict | None:
    normalized_name = item_name.strip().casefold()

    for item in load_items():
        if item["name"].casefold() == normalized_name:
            return item

    return None