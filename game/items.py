from config import ITEMS_FILE
from storage.json_storage import load_json
from models.item import ItemData
from validation.items import validate_items


def load_items() -> list[ItemData]:
    items = load_json(ITEMS_FILE, [])

    return validate_items(items)


def get_item_by_id(item_id: int) -> ItemData | None:
    for item in load_items():
        if item["id"] == item_id:
            return item

    return None


def get_item_by_name(item_name: str) -> ItemData | None:
    normalized_name = item_name.strip().casefold()

    for item in load_items():
        if item["name"].strip().casefold() == normalized_name:
            return item

    return None