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
        "item_id": {
            "type": "integer",
            "description": (
                "The exact item ID obtained from the latest shop_list result. "
                "Never guess or use an ID from conversation history."
            )
        }
    },
    "required": ["item_id"],
    "additionalProperties": False
}

tools: list[FunctionToolParam] = [
    FunctionToolParam(
        type="function",
        name="shop_list",
        description=(
            "Returns the current shop catalog with item IDs, names and prices. "
            "Must be called before every purchase or sale."
        ),
        parameters=empty_parameters,
        strict=True
    ),
    FunctionToolParam(
        type="function",
        name="show_character",
        description=(
            "Returns the current character information, including name, "
            "level, gold and inventory. Always call this tool when the "
            "player requests current character information."
        ),
        parameters=empty_parameters,
        strict=True
    ),
    FunctionToolParam(
        type="function",
        name="buy_item",
        description=(
            "Purchases one item when the player clearly requests a purchase. "
            "Call shop_list first and wait for its result. "
            "Use the exact ID matching the requested item name. "
            "Never guess an item ID."
        ),
        parameters=item_parameters,
        strict=True
    ),
    FunctionToolParam(
        type="function",
        name="sell_item",
        description=(
            "Sells one owned item for half of its catalog price, rounded down. "
            "Only call when the player clearly requests a sale. "
            "Call shop_list first and wait for its result. "
            "Use the exact ID matching the requested item name. "
            "Never guess an item ID."
        ),
        parameters=item_parameters,
        strict=True
    )
]