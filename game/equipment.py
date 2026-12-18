from enums.equipment_slot import EquipmentSlot
from game.character import load_character, save_character
from game.inventory import (
    remove_item,
    get_item_quantity,
    add_item_to_inventory,
    get_equipment_weight
)
from game.items import (
    get_item_by_name,
    get_item_by_id,
    load_items
)
from models.equipment import (
    EquipmentData,
    EquipmentSlotKey,
    EquipmentOverview
)
from models.item import ItemData
from models.equipment_result import EquipmentResult
from validation.equipment import validate_equipment


DEFAULT_EQUIPMENT: EquipmentData = {
    "primary_weapon": None,
    "secondary_weapon": None,
    "body_armor": None,
    "pants": None,
    "boots": None,
    "gloves": None,
    "helmet": None,
    "shoulders": None,
}


def get_default_equipment() -> EquipmentData:
    return DEFAULT_EQUIPMENT.copy()


def equip_item(
    item_name: str,
    slot_name: str
) -> EquipmentResult:

    character = load_character()

    if character is None:
        return {
            "success": False,
            "message": "Character not found."
        }

    item = get_item_by_name(item_name)

    if item is None:
        return {
            "success": False,
            "message": "Item not found."
        }

    try:
        slot = EquipmentSlot(
            slot_name.strip().casefold()
        )
    except ValueError:
        return {
            "success": False,
            "message": "Invalid equipment slot."
        }

    if slot not in item["equipment_slots"]:
        return {
            "success": False,
            "message": "Item cannot be equipped in this slot."
        }

    if get_item_quantity(
        character["inventory"],
        item["id"]
    ) == 0:
        return {
            "success": False,
            "message": "Item is not in the inventory."
        }

    equipment = character["equipment"].copy()
    slot_key: EquipmentSlotKey = slot.value

    if equipment[slot_key] is not None:
        return {
            "success": False,
            "message": "Equipment slot is already occupied."
        }

    equipment[slot_key] = item["id"]

    try:
        validated_equipment = validate_equipment(
            equipment,
            load_items()
        )
    except ValueError as error:
        return {
            "success": False,
            "message": str(error)
        }

    if not remove_item(
        character["inventory"],
        item["id"]
    ):
        return {
            "success": False,
            "message": "Failed to remove item from inventory."
        }

    character["equipment"] = validated_equipment

    save_character(character)

    return {
        "success": True,
        "item": item["name"],
        "slot": slot
    }


def unequip_item(
    slot_name: str
) -> EquipmentResult:

    character = load_character()

    if character is None:
        return {
            "success": False,
            "message": "Character not found."
        }

    try:
        slot = EquipmentSlot(
            slot_name.strip().casefold()
        )
    except ValueError:
        return {
            "success": False,
            "message": "Invalid equipment slot."
        }

    equipment = character["equipment"].copy()
    slot_key: EquipmentSlotKey = slot.value

    item_id = equipment[slot_key]

    if item_id is None:
        return {
            "success": False,
            "message": "Equipment slot is empty."
        }

    item = get_item_by_id(item_id)

    if item is None:
        return {
            "success": False,
            "message": "Equipped item not found."
        }

    equipment[slot_key] = None

    try:
        validated_equipment = validate_equipment(
            equipment,
            load_items()
        )
    except ValueError as error:
        return {
            "success": False,
            "message": str(error)
        }

    add_item_to_inventory(
        character["inventory"],
        item_id
    )

    character["equipment"] = validated_equipment

    save_character(character)

    return {
        "success": True,
        "item": item["name"],
        "slot": slot
    }


def get_equipped_item(
    item_id: int | None
) -> ItemData | None:

    if item_id is None:
        return None

    item = get_item_by_id(item_id)

    if item is None:
        raise ValueError(
            f"Unknown equipped item ID: {item_id}"
        )

    return item


def show_equipment() -> EquipmentOverview | None:
    character = load_character()

    if character is None:
        return None

    equipment = character["equipment"]

    return {
        "primary_weapon": get_equipped_item(
            equipment["primary_weapon"]
        ),
        "secondary_weapon": get_equipped_item(
            equipment["secondary_weapon"]
        ),
        "body_armor": get_equipped_item(
            equipment["body_armor"]
        ),
        "pants": get_equipped_item(
            equipment["pants"]
        ),
        "boots": get_equipped_item(
            equipment["boots"]
        ),
        "gloves": get_equipped_item(
            equipment["gloves"]
        ),
        "helmet": get_equipped_item(
            equipment["helmet"]
        ),
        "shoulders": get_equipped_item(
            equipment["shoulders"]
        ),
        "equipment_weight": float(
            get_equipment_weight(equipment)
        )
    }