from models.inventory import InventoryEntry
from models.item import ItemData


def validate_inventory_entry(data: object) -> InventoryEntry:
    if not isinstance(data, dict):
        raise ValueError("Inventory entry must be a dictionary.")

    item_id = data.get("item_id")
    quantity = data.get("quantity")

    if type(item_id) is not int or item_id <= 0:
        raise ValueError("Invalid inventory item ID.")

    if type(quantity) is not int or quantity <= 0:
        raise ValueError("Invalid inventory item quantity.")

    return {
        "item_id": item_id,
        "quantity": quantity
    }


def validate_inventory(
    data: object,
    items: list[ItemData]
) -> list[InventoryEntry]:

    if not isinstance(data, list):
        raise ValueError("Inventory must be a list.")

    inventory: list[InventoryEntry] = []

    valid_ids = {item["id"] for item in items}
    used_ids: set[int] = set()

    for entry in data:
        validated_entry = validate_inventory_entry(entry)

        item_id = validated_entry["item_id"]

        if item_id not in valid_ids:
            raise ValueError(
                f"Unknown inventory item ID: {item_id}"
            )

        if item_id in used_ids:
            raise ValueError(
                f"Duplicate inventory item ID: {item_id}"
            )

        used_ids.add(item_id)
        inventory.append(validated_entry)

    return inventory