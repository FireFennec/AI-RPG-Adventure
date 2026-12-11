from config import CHARACTER_FILE
from storage.json_storage import load_json, save_json
from game.inventory import migrate_inventory
from game.items import get_item_by_id, load_items
from game.stats import migrate_stats
from models.character import CharacterData, CharacterOverview
from models.inventory import DetailedInventoryEntry
from models.stats import CharacterStats
from validation.character import validate_character


def load_character() -> CharacterData | None:
    if not CHARACTER_FILE.exists():
        return None

    character = load_json(CHARACTER_FILE, {})

    inventory = character.get("inventory")

    if not isinstance(inventory, list):
        raise ValueError("Invalid character inventory.")

    character["inventory"] = migrate_inventory(inventory)

    character["stats"] = migrate_stats(
        character.get("stats", {})
    )

    return validate_character(character, load_items())


def save_character(character: CharacterData) -> None:
    validated_character = validate_character(
        character,
        load_items()
    )

    save_json(CHARACTER_FILE, validated_character)


def show_info() -> CharacterOverview | None:
    character = load_character()

    if character is None:
        return None

    detailed_inventory: list[DetailedInventoryEntry] = []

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
        "name": character["name"],
        "level": character["level"],
        "gold": character["gold"],
        "inventory": detailed_inventory
    }


def show_character_stats() -> CharacterStats | None:
    character = load_character()

    if character is None:
        return None

    return character["stats"]