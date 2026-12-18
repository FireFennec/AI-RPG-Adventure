from openai.types.responses import FunctionToolParam

from enums.equipment_slot import EquipmentSlot


empty_parameters: dict[str, object] = {
    "type": "object",
    "properties": {},
    "required": [],
    "additionalProperties": False
}


item_parameters: dict[str, object] = {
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


slot_property: dict[str, object] = {
    "type": "string",
    "enum": [slot.value for slot in EquipmentSlot],
    "description": "The target equipment slot."
}


equip_parameters: dict[str, object] = {
    "type": "object",
    "properties": {
        "item_name": {
            "type": "string",
            "description": (
                "The exact item name from the character inventory."
            )
        },
        "slot_name": slot_property
    },
    "required": ["item_name", "slot_name"],
    "additionalProperties": False
}


unequip_parameters: dict[str, object] = {
    "type": "object",
    "properties": {
        "slot_name": slot_property
    },
    "required": ["slot_name"],
    "additionalProperties": False
}


tools: list[FunctionToolParam] = [
    FunctionToolParam(
        type="function",
        name="shop_list",
        description=(
            "Returns the current item catalog, including names, "
            "IDs, categories, prices, weights, descriptions, "
            "equipment slots and required hands."
        ),
        parameters=empty_parameters,
        strict=True
    ),
    FunctionToolParam(
        type="function",
        name="show_character",
        description=(
            "Returns current character information, including "
            "name, level, gold, detailed inventory, inventory weight, "
            "equipment weight, total weight and carrying capacity. "
            "Does not include character statistics or equipment details."
        ),
        parameters=empty_parameters,
        strict=True
    ),
    FunctionToolParam(
        type="function",
        name="show_character_stats",
        description=(
            "Returns the current character statistics. "
            "Use only when the player explicitly requests "
            "an overview of character statistics."
        ),
        parameters=empty_parameters,
        strict=True
    ),
    FunctionToolParam(
        type="function",
        name="buy_item",
        description=(
            "Purchases one item when the player clearly requests "
            "a purchase. Call shop_list first and use the exact "
            "item name from the catalog."
        ),
        parameters=item_parameters,
        strict=True
    ),
    FunctionToolParam(
        type="function",
        name="sell_item",
        description=(
            "Sells one item from the inventory for half of its "
            "catalog price, rounded down. "
            "Equipped items cannot be sold directly. "
            "Call shop_list first and use the exact "
            "item name from the catalog."
        ),
        parameters=item_parameters,
        strict=True
    ),
    FunctionToolParam(
        type="function",
        name="show_equipment",
        description=(
            "Returns all current equipment slots, equipped item "
            "details and total equipment weight. "
            "Use when the player requests equipment information."
        ),
        parameters=empty_parameters,
        strict=True
    ),
    FunctionToolParam(
        type="function",
        name="equip_item",
        description=(
            "Equips one item from the character inventory "
            "into the specified equipment slot. "
            "Use only when the player clearly requests equipping. "
            "Call show_character and show_equipment first. "
            "Occupied slots cannot be replaced automatically."
        ),
        parameters=equip_parameters,
        strict=True
    ),
    FunctionToolParam(
        type="function",
        name="unequip_item",
        description=(
            "Removes an equipped item from the specified slot "
            "and returns it to the character inventory. "
            "Use only when the player clearly requests unequipping. "
            "Call show_equipment first."
        ),
        parameters=unequip_parameters,
        strict=True
    )
]