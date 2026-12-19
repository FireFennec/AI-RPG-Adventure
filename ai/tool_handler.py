import json
from inspect import signature

from openai.types.responses import Response
from openai.types.responses.response_input_param import FunctionCallOutput

from ai.tool_registry import TOOL_REGISTRY


def process_tool_calls(
    response: Response,
    selected_instructions: str
) -> tuple[list[FunctionCallOutput], str]:

    function_results: list[FunctionCallOutput] = []

    for output in response.output:
        if output.type != "function_call":
            continue

        definition = TOOL_REGISTRY.get(output.name)
        result: object

        if definition is None:
            result = {
                "success": False,
                "message": "Unknown tool."
            }
        else:
            try:
                arguments = json.loads(output.arguments)

                signature(definition.handler).bind(**arguments)

            except (json.JSONDecodeError, TypeError):
                result = {
                    "success": False,
                    "message": "Invalid tool arguments."
                }
            else:
                result = definition.handler(**arguments)

                if definition.instructions is not None:
                    selected_instructions = definition.instructions

        function_result: FunctionCallOutput = {
            "type": "function_call_output",
            "call_id": output.call_id,
            "output": json.dumps(result, ensure_ascii=False)
        }

        function_results.append(function_result)

    return function_results, selected_instructions