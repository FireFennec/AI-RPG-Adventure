from enums.equipment_slot import EquipmentSlot
from models.equipment import EquipmentData
from models.item import ItemData


def validate_equipped_item(
    data: object,
    slot: EquipmentSlot,
    items: list[ItemData]
) -> int | None:

    if data is None:
        return None

    if type(data) is not int or data <= 0:
        raise ValueError(
            f"Invalid item ID in equipment slot: {slot}"
        )

    item = next(
        (item for item in items if item["id"] == data),
        None
    )

    if item is None:
        raise ValueError(
            f"Unknown equipped item ID: {data}"
        )

    if slot not in item["equipment_slots"]:
        raise ValueError(
            f"Item {item['name']} cannot be equipped in {slot}."
        )

    return data


def validate_weapon_combination(
    equipment: EquipmentData,
    items: list[ItemData]
) -> None:

    primary_id = equipment["primary_weapon"]
    secondary_id = equipment["secondary_weapon"]

    if secondary_id is None:
        return

    if primary_id is None:
        raise ValueError(
            "Secondary weapon requires a primary weapon."
        )

    primary_item = next(
        (item for item in items if item["id"] == primary_id),
        None
    )

    if primary_item is None:
        raise ValueError(
            f"Unknown primary weapon ID: {primary_id}"
        )

    if primary_item["required_hands"] != 1:
        raise ValueError(
            "Secondary weapon requires a one-handed primary weapon."
        )


def validate_equipment(
    data: object,
    items: list[ItemData]
) -> EquipmentData:

    if not isinstance(data, dict):
        raise ValueError("Equipment must be a dictionary.")

    expected_slots = {slot.value for slot in EquipmentSlot}

    if set(data.keys()) != expected_slots:
        raise ValueError("Invalid equipment slots.")

    equipment: EquipmentData = {
        "primary_weapon": validate_equipped_item(
            data["primary_weapon"],
            EquipmentSlot.PRIMARY_WEAPON,
            items
        ),
        "secondary_weapon": validate_equipped_item(
            data["secondary_weapon"],
            EquipmentSlot.SECONDARY_WEAPON,
            items
        ),
        "body_armor": validate_equipped_item(
            data["body_armor"],
            EquipmentSlot.BODY_ARMOR,
            items
        ),
        "pants": validate_equipped_item(
            data["pants"],
            EquipmentSlot.PANTS,
            items
        ),
        "boots": validate_equipped_item(
            data["boots"],
            EquipmentSlot.BOOTS,
            items
        ),
        "gloves": validate_equipped_item(
            data["gloves"],
            EquipmentSlot.GLOVES,
            items
        ),
        "helmet": validate_equipped_item(
            data["helmet"],
            EquipmentSlot.HELMET,
            items
        ),
        "shoulders": validate_equipped_item(
            data["shoulders"],
            EquipmentSlot.SHOULDERS,
            items
        )
    }

    validate_weapon_combination(equipment, items)

    return equipment