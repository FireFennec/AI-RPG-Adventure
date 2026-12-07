from config import CHARACTER_FILE
from storage.json_storage import load_json, save_json
from game.inventory import migrate_inventory
from game.items import get_item_by_id


def load_character() -> dict:
    character = load_json(CHARACTER_FILE, {})

    if character:
        character["inventory"] = migrate_inventory(
            character["inventory"]
        )

    return character


def save_character(character: dict) -> None:
    save_json(CHARACTER_FILE, character)


def show_info() -> dict:
    character = load_character()

    if not character:
        return {}

    detailed_inventory = []

    for entry in character["inventory"]:
        item = get_item_by_id(entry["item_id"])

        if item is None:
            raise ValueError(
                f"Unknown item ID: {entry['item_id']}"
            )

        detailed_inventory.append({
            **item,
            "quantity": entry["quantity"]
        })

    return {
        **character,
        "inventory": detailed_inventory
    }