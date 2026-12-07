from game.items import get_item_by_name


def migrate_inventory(inventory: list) -> list[dict]:
    migrated_inventory = []

    for entry in inventory:
        if isinstance(entry, dict):
            item_id = entry["item_id"]
            quantity = entry["quantity"]

        elif isinstance(entry, str):
            item = get_item_by_name(entry)

            if item is None:
                raise ValueError(f"Unknown inventory item: {entry}")

            item_id = item["id"]
            quantity = 1

        else:
            raise ValueError("Invalid inventory entry.")

        if type(item_id) is not int or item_id <= 0:
            raise ValueError("Invalid item ID.")

        if type(quantity) is not int or quantity <= 0:
            raise ValueError("Invalid item quantity.")

        for migrated_item in migrated_inventory:
            if migrated_item["item_id"] == item_id:
                migrated_item["quantity"] += quantity
                break
        else:
            migrated_inventory.append({
                "item_id": item_id,
                "quantity": quantity
            })

    return migrated_inventory


def get_item_quantity(inventory: list[dict], item_id: int) -> int:
    for entry in inventory:
        if entry["item_id"] == item_id:
            return entry["quantity"]

    return 0


def add_item(
    inventory: list[dict],
    item_id: int,
    quantity: int = 1
) -> None:
    if type(quantity) is not int or quantity <= 0:
        raise ValueError("Invalid item quantity.")

    for entry in inventory:
        if entry["item_id"] == item_id:
            entry["quantity"] += quantity
            return

    inventory.append({
        "item_id": item_id,
        "quantity": quantity
    })


def remove_item(
    inventory: list[dict],
    item_id: int,
    quantity: int = 1
) -> bool:
    if type(quantity) is not int or quantity <= 0:
        raise ValueError("Invalid item quantity.")

    for entry in inventory:
        if entry["item_id"] == item_id:
            if entry["quantity"] < quantity:
                return False

            entry["quantity"] -= quantity

            if entry["quantity"] == 0:
                inventory.remove(entry)

            return True

    return False