from decimal import Decimal

from game.items import load_items
from models.inventory import InventoryEntry
from models.equipment import EquipmentData


def get_inventory_weight(
    inventory: list[InventoryEntry]
) -> Decimal:

    items = load_items()

    item_weights = {
        item["id"]: Decimal(str(item["weight"]))
        for item in items
    }

    total_weight = Decimal("0")

    for entry in inventory:
        item_id = entry["item_id"]

        if item_id not in item_weights:
            raise ValueError(f"Unknown item ID: {item_id}")

        total_weight += (
            item_weights[item_id] * entry["quantity"]
        )

    return total_weight


def get_equipment_weight(
    equipment: EquipmentData
) -> Decimal:

    items = load_items()

    item_weights = {
        item["id"]: Decimal(str(item["weight"]))
        for item in items
    }

    total_weight = Decimal("0")

    for item_id in equipment.values():
        if item_id is None:
            continue

        if item_id not in item_weights:
            raise ValueError(
                f"Unknown equipped item ID: {item_id}"
            )

        total_weight += item_weights[item_id]

    return total_weight


def get_total_weight(
    inventory: list[InventoryEntry],
    equipment: EquipmentData
) -> Decimal:

    return (
        get_inventory_weight(inventory)
        + get_equipment_weight(equipment)
    )


def get_remaining_capacity(
    inventory: list[InventoryEntry],
    carrying_capacity: int,
    equipment: EquipmentData
) -> Decimal:

    current_weight = get_total_weight(
        inventory,
        equipment
    )

    return Decimal(carrying_capacity) - current_weight


def can_carry_item(
    inventory: list[InventoryEntry],
    carrying_capacity: int,
    item_id: int,
    equipment: EquipmentData,
    quantity: int = 1
) -> bool:

    if type(item_id) is not int or item_id <= 0:
        raise ValueError("Invalid item ID.")

    if type(quantity) is not int or quantity <= 0:
        raise ValueError("Invalid item quantity.")

    items = load_items()

    item = next(
        (item for item in items if item["id"] == item_id),
        None
    )

    if item is None:
        raise ValueError(f"Unknown item ID: {item_id}")

    remaining_capacity = get_remaining_capacity(
        inventory,
        carrying_capacity,
        equipment
    )

    additional_weight = (
        Decimal(str(item["weight"])) * quantity
    )

    return additional_weight <= remaining_capacity


def get_item_quantity(
    inventory: list[InventoryEntry],
    item_id: int
) -> int:

    for entry in inventory:
        if entry["item_id"] == item_id:
            return entry["quantity"]

    return 0


def add_item_to_inventory(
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


def add_item(
    inventory: list[InventoryEntry],
    carrying_capacity: int,
    item_id: int,
    equipment: EquipmentData,
    quantity: int = 1
) -> bool:

    if not can_carry_item(
        inventory,
        carrying_capacity,
        item_id,
        equipment,
        quantity
    ):
        return False

    add_item_to_inventory(
        inventory,
        item_id,
        quantity
    )

    return True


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