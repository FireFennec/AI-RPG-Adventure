from math import isfinite
from typing import Literal

from enums.equipment_slot import EquipmentSlot
from models.item import ItemData


def validate_weight(data: object) -> float:
    if isinstance(data, bool) or not isinstance(data, (int, float)):
        raise ValueError("Invalid item weight.")

    try:
        weight = float(data)
    except OverflowError as error:
        raise ValueError("Invalid item weight.") from error

    if not isfinite(weight) or weight < 0:
        raise ValueError("Invalid item weight.")

    return weight


def validate_equipment_slots(data: object) -> list[EquipmentSlot]:
    if not isinstance(data, list):
        raise ValueError("Equipment slots must be a list.")

    slots: list[EquipmentSlot] = []

    for entry in data:
        if not isinstance(entry, str):
            raise ValueError("Invalid equipment slot.")

        try:
            slot = EquipmentSlot(entry)
        except ValueError as error:
            raise ValueError(
                f"Unknown equipment slot: {entry}"
            ) from error

        if slot in slots:
            raise ValueError(
                f"Duplicate equipment slot: {slot}"
            )

        slots.append(slot)

    return slots


def validate_required_hands(data: object) -> Literal[0, 1, 2]:
    if type(data) is not int:
        raise ValueError("Invalid required hands.")

    if data == 0:
        return 0

    if data == 1:
        return 1

    if data == 2:
        return 2

    raise ValueError("Required hands must be 0, 1 or 2.")


def validate_item(data: object) -> ItemData:
    if not isinstance(data, dict):
        raise ValueError("Item must be a dictionary.")

    item_id = data.get("id")
    name = data.get("name")
    category = data.get("category")
    price = data.get("price")
    weight = validate_weight(data.get("weight"))
    description = data.get("description")

    equipment_slots = validate_equipment_slots(
        data.get("equipment_slots")
    )

    required_hands = validate_required_hands(
        data.get("required_hands")
    )

    if type(item_id) is not int or item_id <= 0:
        raise ValueError("Invalid item ID.")

    if not isinstance(name, str) or not name.strip():
        raise ValueError("Invalid item name.")

    if not isinstance(category, str) or not category.strip():
        raise ValueError("Invalid item category.")

    if type(price) is not int or price < 0:
        raise ValueError("Invalid item price.")

    if not isinstance(description, str) or not description.strip():
        raise ValueError("Invalid item description.")

    validate_equipment_configuration(
        category,
        equipment_slots,
        required_hands
    )

    return {
        "id": item_id,
        "name": name,
        "category": category,
        "price": price,
        "weight": weight,
        "description": description,
        "equipment_slots": equipment_slots,
        "required_hands": required_hands
    }


def validate_equipment_configuration(
    category: str,
    slots: list[EquipmentSlot],
    required_hands: Literal[0, 1, 2]
) -> None:

    weapon_slots = {
        EquipmentSlot.PRIMARY_WEAPON,
        EquipmentSlot.SECONDARY_WEAPON
    }

    if category == "weapon":
        if required_hands == 1:
            if set(slots) != weapon_slots:
                raise ValueError(
                    "Invalid one-handed weapon slots."
                )

        elif required_hands == 2:
            if set(slots) != {EquipmentSlot.PRIMARY_WEAPON}:
                raise ValueError(
                    "Invalid two-handed weapon slots."
                )

        else:
            raise ValueError(
                "Weapon must require one or two hands."
            )

    elif category == "shield":
        if required_hands != 1:
            raise ValueError(
                "Shield must require one hand."
            )

        if set(slots) != {EquipmentSlot.SECONDARY_WEAPON}:
            raise ValueError(
                "Invalid shield equipment slot."
            )

    else:
        if required_hands != 0:
            raise ValueError(
                "Non-weapon item cannot require hands."
            )

        if weapon_slots.intersection(slots):
            raise ValueError(
                "Invalid weapon slot for non-weapon item."
            )

        if len(slots) > 1:
            raise ValueError(
                "Non-weapon item cannot occupy multiple slots."
            )


def validate_items(data: object) -> list[ItemData]:
    if not isinstance(data, list):
        raise ValueError("Item catalog must be a list.")

    if not data:
        raise ValueError("Item catalog must not be empty.")

    items: list[ItemData] = []
    used_ids: set[int] = set()
    used_names: set[str] = set()

    for entry in data:
        item = validate_item(entry)

        item_id = item["id"]
        normalized_name = item["name"].strip().casefold()

        if item_id in used_ids:
            raise ValueError(f"Duplicate item ID: {item_id}")

        if normalized_name in used_names:
            raise ValueError(
                f"Duplicate item name: {item['name']}"
            )

        used_ids.add(item_id)
        used_names.add(normalized_name)

        items.append(item)

    return items