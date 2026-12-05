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
            "description": "The unique ID of the item from the shop catalog."
        }
    },
    "required": ["item_id"],
    "additionalProperties": False
}


tools: list[FunctionToolParam] = [
    FunctionToolParam(
        type="function",
        name="shop_list",
        description="Shows the player the items available in the merchant's shop.",
        parameters=empty_parameters,
        strict=True
    ),
    FunctionToolParam(
        type="function",
        name="show_character",
        description="Shows the player's character information, including name, level, gold and inventory.",
        parameters=empty_parameters,
        strict=True
    ),
    FunctionToolParam(
        type="function",
        name="buy_item",
        description="Purchases an item when the player clearly requests a purchase. Never guess an item ID.",
        parameters=item_parameters,
        strict=True
    ),
    FunctionToolParam(
        type="function",
        name="sell_item",
        description="Sells one item from the player's inventory for half of its catalog price, rounded down, when the player clearly requests a sale. Never guess an item ID.",
        parameters=item_parameters,
        strict=True
    )
]