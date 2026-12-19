from openai.types.responses import FunctionToolParam

from ai.tools.parameters import (
    EMPTY_PARAMETERS,
    EQUIP_PARAMETERS,
    UNEQUIP_PARAMETERS
)


SHOW_EQUIPMENT_TOOL = FunctionToolParam(
    type="function",
    name="show_equipment",
    description=(
        "Returns all current equipment slots, equipped item "
        "details and total equipment weight. "
        "Use when the player requests equipment information."
    ),
    parameters=EMPTY_PARAMETERS,
    strict=True
)


EQUIP_ITEM_TOOL = FunctionToolParam(
    type="function",
    name="equip_item",
    description=(
        "Equips one item from the character inventory "
        "into the specified equipment slot. "
        "Use only when the player clearly requests equipping. "
        "Call show_character and show_equipment first. "
        "Occupied slots cannot be replaced automatically."
    ),
    parameters=EQUIP_PARAMETERS,
    strict=True
)


UNEQUIP_ITEM_TOOL = FunctionToolParam(
    type="function",
    name="unequip_item",
    description=(
        "Removes an equipped item from the specified slot "
        "and returns it to the character inventory. "
        "Use only when the player clearly requests unequipping. "
        "Call show_equipment first."
    ),
    parameters=UNEQUIP_PARAMETERS,
    strict=True
)