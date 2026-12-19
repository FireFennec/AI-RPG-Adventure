from enums.equipment_slot import EquipmentSlot


EMPTY_PARAMETERS: dict[str, object] = {
    "type": "object",
    "properties": {},
    "required": [],
    "additionalProperties": False
}


ITEM_PARAMETERS: dict[str, object] = {
    "type": "object",
    "properties": {
        "item_name": {
            "type": "string",
            "description": (
                "The exact item name obtained from the latest "
                "shop_list result. Never invent item names."
            )
        }
    },
    "required": ["item_name"],
    "additionalProperties": False
}


SLOT_PROPERTY: dict[str, object] = {
    "type": "string",
    "enum": [slot.value for slot in EquipmentSlot],
    "description": "The target equipment slot."
}


EQUIP_PARAMETERS: dict[str, object] = {
    "type": "object",
    "properties": {
        "item_name": {
            "type": "string",
            "description": (
                "The exact item name from the character inventory."
            )
        },
        "slot_name": SLOT_PROPERTY
    },
    "required": ["item_name", "slot_name"],
    "additionalProperties": False
}


UNEQUIP_PARAMETERS: dict[str, object] = {
    "type": "object",
    "properties": {
        "slot_name": SLOT_PROPERTY
    },
    "required": ["slot_name"],
    "additionalProperties": False
}