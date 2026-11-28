import json
from openai.types.responses.response_input_param import FunctionCallOutput
from merchant import shop_list, buy_item
from character import show_info
from prompts import character_instructions


def process_tool_calls(response, selected_instructions: str) -> tuple[list[FunctionCallOutput], str]:
    function_results: list[FunctionCallOutput] = []

    for output in response.output:
        if output.type == "function_call":

            if output.name == "shop_list":
                result = shop_list()

            elif output.name == "show_character":
                result = show_info()
                selected_instructions = character_instructions

            elif output.name == "buy_item":
                arguments = json.loads(output.arguments)
                result = buy_item(arguments["item_id"])

            else:
                continue

            function_result: FunctionCallOutput = {
                "type": "function_call_output",
                "call_id": output.call_id,
                "output": json.dumps(result, ensure_ascii=False)
            }

            function_results.append(function_result)

    return function_results, selected_instructions