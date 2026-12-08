from openai.types.responses import FunctionToolParam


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


tools: list[FunctionToolParam] = [
    FunctionToolParam(
        type="function",
        name="shop_list",
        description=(
            "Returns the current item catalog, including names, "
            "IDs, categories, prices and descriptions."
        ),
        parameters=empty_parameters,
        strict=True
    ),
    FunctionToolParam(
        type="function",
        name="show_character",
        description=(
            "Returns current character information, including "
            "name, level, gold and detailed inventory with quantities. "
            "Does not include character statistics."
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
            "Sells one owned item for half of its catalog price, "
            "rounded down. Call shop_list first and use the "
            "exact item name from the catalog."
        ),
        parameters=item_parameters,
        strict=True
    )
]