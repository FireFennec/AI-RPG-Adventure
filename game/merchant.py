from game.character import load_character, save_character
from game.items import load_items, get_item_by_name
from game.inventory import add_item, remove_item
from models.item import ItemData
from models.transaction import TransactionResult


def shop_list() -> list[ItemData]:
    return load_items()


def buy_item(item_name: str) -> TransactionResult:
    item = get_item_by_name(item_name)

    if item is None:
        return {
            "success": False,
            "message": "Item not found."
        }

    character = load_character()

    if character is None:
        return {
            "success": False,
            "message": "Character data not found."
        }

    price = item["price"]

    if character["gold"] < price:
        return {
            "success": False,
            "message": "Not enough gold to purchase the item."
        }

    if not add_item(
        character["inventory"],
        character["stats"]["carrying_capacity"],
        item["id"],
        character["equipment"]
    ):
        return {
            "success": False,
            "message": "Not enough carrying capacity to purchase the item."
        }

    character["gold"] -= price

    save_character(character)

    return {
        "success": True,
        "item": item["name"],
        "price": price,
        "remaining_gold": character["gold"]
    }


def sell_item(item_name: str) -> TransactionResult:
    item = get_item_by_name(item_name)

    if item is None:
        return {
            "success": False,
            "message": "Item not found."
        }

    character = load_character()

    if character is None:
        return {
            "success": False,
            "message": "Character data not found."
        }

    if not remove_item(character["inventory"], item["id"]):

        if item["id"] in character["equipment"].values():
            return {
                "success": False,
                "message": "Item must be unequipped before selling."
            }

        return {
            "success": False,
            "message": "Item not found in inventory."
        }

    sell_price = item["price"] // 2

    character["gold"] += sell_price

    save_character(character)

    return {
        "success": True,
        "item": item["name"],
        "price": sell_price,
        "remaining_gold": character["gold"]
    }