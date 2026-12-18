import json
from inspect import signature
from collections.abc import Callable

from openai.types.responses import Response
from openai.types.responses.response_input_param import FunctionCallOutput

from game.merchant import shop_list, buy_item, sell_item
from game.character import show_info, show_character_stats
from game.equipment import (
    show_equipment,
    equip_item,
    unequip_item
)
from ai.prompts import character_instructions


TOOL_HANDLERS: dict[str, Callable[..., object]] = {
    "shop_list": shop_list,
    "show_character": show_info,
    "show_character_stats": show_character_stats,
    "buy_item": buy_item,
    "sell_item": sell_item,
    "show_equipment": show_equipment,
    "equip_item": equip_item,
    "unequip_item": unequip_item
}


def process_tool_calls(
    response: Response,
    selected_instructions: str
) -> tuple[list[FunctionCallOutput], str]:

    function_results: list[FunctionCallOutput] = []

    for output in response.output:
        if output.type != "function_call":
            continue

        handler = TOOL_HANDLERS.get(output.name)
        result: object

        if handler is None:
            result = {
                "success": False,
                "message": "Unknown tool."
            }
        else:
            try:
                arguments = json.loads(output.arguments)
                signature(handler).bind(**arguments)

            except (json.JSONDecodeError, TypeError):
                result = {
                    "success": False,
                    "message": "Invalid tool arguments."
                }
            else:
                result = handler(**arguments)

                if output.name in (
                    "show_character",
                    "show_character_stats",
                    "show_equipment",
                    "equip_item",
                    "unequip_item"
                ):
                    selected_instructions = character_instructions

        function_result: FunctionCallOutput = {
            "type": "function_call_output",
            "call_id": output.call_id,
            "output": json.dumps(result, ensure_ascii=False)
        }

        function_results.append(function_result)

    return function_results, selected_instructions