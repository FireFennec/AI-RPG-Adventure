from config import CHARACTER_FILE
from storage.json_storage import load_json, save_json
from game.inventory import migrate_inventory
from game.items import get_item_by_id
from game.stats import migrate_stats


def load_character() -> dict:
    character = load_json(CHARACTER_FILE, {})

    if character:
        character["inventory"] = migrate_inventory(
            character["inventory"]
        )

        character["stats"] = migrate_stats(
            character.get("stats", {})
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

    character["inventory"] = detailed_inventory
    character.pop("stats", None)

    return character


def show_character_stats() -> dict:
    character = load_character()

    if not character:
        return {}

    return character["stats"]