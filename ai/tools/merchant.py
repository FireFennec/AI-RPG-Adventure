from openai.types.responses import FunctionToolParam

from ai.tools.parameters import (
    EMPTY_PARAMETERS,
    ITEM_PARAMETERS
)


SHOP_LIST_TOOL = FunctionToolParam(
    type="function",
    name="shop_list",
    description=(
        "Returns the current item catalog, including names, "
        "IDs, categories, prices, weights, descriptions, "
        "equipment slots and required hands."
    ),
    parameters=EMPTY_PARAMETERS,
    strict=True
)


BUY_ITEM_TOOL = FunctionToolParam(
    type="function",
    name="buy_item",
    description=(
        "Purchases one item when the player clearly requests "
        "a purchase. Call shop_list first and use the exact "
        "item name from the catalog."
    ),
    parameters=ITEM_PARAMETERS,
    strict=True
)


SELL_ITEM_TOOL = FunctionToolParam(
    type="function",
    name="sell_item",
    description=(
        "Sells one item from the inventory for half of its "
        "catalog price, rounded down. "
        "Equipped items cannot be sold directly. "
        "Call shop_list first and use the exact "
        "item name from the catalog."
    ),
    parameters=ITEM_PARAMETERS,
    strict=True
)