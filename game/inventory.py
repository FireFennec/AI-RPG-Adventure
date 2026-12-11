from game.items import load_items
from models.inventory import InventoryEntry
from validation.inventory import validate_inventory


def migrate_inventory(inventory: list[object]) -> list[InventoryEntry]:
    items = load_items()

    if all(isinstance(entry, dict) for entry in inventory):
        return validate_inventory(inventory, items)

    migrated_inventory: list[InventoryEntry] = []

    for entry in inventory:
        if not isinstance(entry, str):
            raise ValueError("Invalid legacy inventory entry.")

        normalized_name = entry.strip().casefold()

        item = next(
            (
                item for item in items
                if item["name"].strip().casefold() == normalized_name
            ),
            None
        )

        if item is None:
            raise ValueError(f"Unknown inventory item: {entry}")

        add_item(migrated_inventory, item["id"])

    return validate_inventory(migrated_inventory, items)


def get_item_quantity(
    inventory: list[InventoryEntry],
    item_id: int
) -> int:
    for entry in inventory:
        if entry["item_id"] == item_id:
            return entry["quantity"]

    return 0


def add_item(
    inventory: list[InventoryEntry],
    item_id: int,
    quantity: int = 1
) -> None:
    if type(item_id) is not int or item_id <= 0:
        raise ValueError("Invalid item ID.")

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
    inventory: list[InventoryEntry],
    item_id: int,
    quantity: int = 1
) -> bool:
    if type(item_id) is not int or item_id <= 0:
        raise ValueError("Invalid item ID.")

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