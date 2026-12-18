from models.character import CharacterData
from models.item import ItemData

from validation.inventory import validate_inventory
from validation.stats import validate_stats
from validation.equipment import validate_equipment


def validate_character(
    data: object,
    items: list[ItemData]
) -> CharacterData:

    if not isinstance(data, dict):
        raise ValueError("Character must be a dictionary.")

    name = data.get("name")
    level = data.get("level")
    gold = data.get("gold")

    if not isinstance(name, str) or not name.strip():
        raise ValueError("Invalid character name.")

    if type(level) is not int or level < 1:
        raise ValueError("Invalid character level.")

    if type(gold) is not int or gold < 0:
        raise ValueError("Invalid character gold.")

    inventory = validate_inventory(
        data.get("inventory"),
        items
    )

    stats = validate_stats(
        data.get("stats")
    )

    equipment = validate_equipment(
        data.get("equipment"),
        items
    )

    return {
        "name": name,
        "level": level,
        "gold": gold,
        "inventory": inventory,
        "stats": stats,
        "equipment": equipment
    }