from collections.abc import Callable, Sequence
from dataclasses import dataclass

from openai.types.responses import FunctionToolParam

from ai.prompts import character_instructions

from ai.tools.character import (
    SHOW_CHARACTER_TOOL,
    SHOW_CHARACTER_STATS_TOOL
)
from ai.tools.equipment import (
    SHOW_EQUIPMENT_TOOL,
    EQUIP_ITEM_TOOL,
    UNEQUIP_ITEM_TOOL
)
from ai.tools.merchant import (
    SHOP_LIST_TOOL,
    BUY_ITEM_TOOL,
    SELL_ITEM_TOOL
)

from game.character import show_info, show_character_stats
from game.equipment import show_equipment, equip_item, unequip_item
from game.merchant import shop_list, buy_item, sell_item


@dataclass(frozen=True)
class ToolDefinition:
    schema: FunctionToolParam
    handler: Callable[..., object]
    instructions: str | None = None


class ToolRegistry:

    def __init__(
        self,
        definitions: Sequence[ToolDefinition]
    ) -> None:
        self._definitions: dict[str, ToolDefinition] = {}

        for definition in definitions:
            name = definition.schema["name"]

            if name in self._definitions:
                raise ValueError(f"Duplicate tool name: {name}")

            self._definitions[name] = definition

    def get(self, name: str) -> ToolDefinition | None:
        return self._definitions.get(name)

    def get_tools(self) -> list[FunctionToolParam]:
        return [
            definition.schema
            for definition in self._definitions.values()
        ]


TOOL_REGISTRY = ToolRegistry([
    ToolDefinition(
        schema=SHOP_LIST_TOOL,
        handler=shop_list
    ),
    ToolDefinition(
        schema=SHOW_CHARACTER_TOOL,
        handler=show_info,
        instructions=character_instructions
    ),
    ToolDefinition(
        schema=SHOW_CHARACTER_STATS_TOOL,
        handler=show_character_stats,
        instructions=character_instructions
    ),
    ToolDefinition(
        schema=BUY_ITEM_TOOL,
        handler=buy_item
    ),
    ToolDefinition(
        schema=SELL_ITEM_TOOL,
        handler=sell_item
    ),
    ToolDefinition(
        schema=SHOW_EQUIPMENT_TOOL,
        handler=show_equipment,
        instructions=character_instructions
    ),
    ToolDefinition(
        schema=EQUIP_ITEM_TOOL,
        handler=equip_item,
        instructions=character_instructions
    ),
    ToolDefinition(
        schema=UNEQUIP_ITEM_TOOL,
        handler=unequip_item,
        instructions=character_instructions
    )
])