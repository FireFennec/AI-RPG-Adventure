import json

from unittest import TestCase
from unittest.mock import patch

from openai.types.responses import (
    Response,
    ResponseFunctionToolCall,
    ResponseOutputMessage
)

from ai.prompts import instructions, character_instructions
from ai.tool_handler import process_tool_calls
from ai.tool_registry import ToolDefinition, ToolRegistry
from ai.tools.character import SHOW_CHARACTER_TOOL
from ai.tools.merchant import BUY_ITEM_TOOL


def mock_purchase(item_name: str) -> dict[str, object]:
    return {
        "success": True,
        "item": item_name
    }


def mock_character() -> dict[str, object]:
    return {
        "name": "Test Character",
        "gold": 100
    }


def create_function_call(
    name: str,
    arguments: str = "{}",
    call_id: str = "call_test"
) -> ResponseFunctionToolCall:
    return ResponseFunctionToolCall(
        type="function_call",
        name=name,
        arguments=arguments,
        call_id=call_id
    )


def create_response(
    *outputs: ResponseFunctionToolCall | ResponseOutputMessage
) -> Response:
    return Response.model_construct(
        output=list(outputs)
    )


class ToolHandlerTests(TestCase):

    def setUp(self) -> None:
        super().setUp()

        registry = ToolRegistry([
            ToolDefinition(
                schema=BUY_ITEM_TOOL,
                handler=mock_purchase
            ),
            ToolDefinition(
                schema=SHOW_CHARACTER_TOOL,
                handler=mock_character,
                instructions=character_instructions
            )
        ])

        patcher = patch(
            "ai.tool_handler.TOOL_REGISTRY",
            registry
        )

        patcher.start()
        self.addCleanup(patcher.stop)

    def test_successful_tool_call(self) -> None:
        response = create_response(
            create_function_call(
                "buy_item",
                '{"item_name": "simple bow"}'
            )
        )

        results, selected = process_tool_calls(
            response,
            instructions
        )

        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["type"], "function_call_output")
        self.assertEqual(results[0]["call_id"], "call_test")

        self.assertEqual(
            results[0]["output"],
            json.dumps({
                "success": True,
                "item": "simple bow"
            })
        )

        self.assertEqual(selected, instructions)

    def test_instruction_switching(self) -> None:
        response = create_response(
            create_function_call("show_character")
        )

        results, selected = process_tool_calls(
            response,
            instructions
        )

        self.assertEqual(len(results), 1)
        self.assertEqual(selected, character_instructions)

    def test_unknown_tool(self) -> None:
        response = create_response(
            create_function_call("unknown_tool")
        )

        results, selected = process_tool_calls(
            response,
            instructions
        )

        self.assertEqual(
            results[0]["output"],
            json.dumps({
                "success": False,
                "message": "Unknown tool."
            })
        )

        self.assertEqual(selected, instructions)

    def test_invalid_arguments(self) -> None:
        invalid_arguments = [
            "{invalid json",
            "[]",
            "{}",
            '{"item_name": "simple bow", "extra": true}'
        ]

        for arguments in invalid_arguments:
            with self.subTest(arguments=arguments):
                response = create_response(
                    create_function_call(
                        "buy_item",
                        arguments
                    )
                )

                results, selected = process_tool_calls(
                    response,
                    instructions
                )

                self.assertEqual(
                    results[0]["output"],
                    json.dumps({
                        "success": False,
                        "message": "Invalid tool arguments."
                    })
                )

                self.assertEqual(selected, instructions)

    def test_invalid_arguments_preserve_instructions(self) -> None:
        response = create_response(
            create_function_call(
                "show_character",
                '{"unexpected": true}'
            )
        )

        results, selected = process_tool_calls(
            response,
            instructions
        )

        self.assertEqual(
            results[0]["output"],
            json.dumps({
                "success": False,
                "message": "Invalid tool arguments."
            })
        )

        self.assertEqual(selected, instructions)

    def test_multiple_tool_calls(self) -> None:
        response = create_response(
            create_function_call(
                "show_character",
                call_id="call_1"
            ),
            create_function_call(
                "buy_item",
                '{"item_name": "simple bow"}',
                call_id="call_2"
            )
        )

        results, selected = process_tool_calls(
            response,
            instructions
        )

        self.assertEqual(len(results), 2)
        self.assertEqual(results[0]["call_id"], "call_1")
        self.assertEqual(results[1]["call_id"], "call_2")
        self.assertEqual(selected, character_instructions)

    def test_non_function_output(self) -> None:
        message = ResponseOutputMessage(
            id="message_test",
            type="message",
            role="assistant",
            status="completed",
            content=[]
        )

        response = create_response(message)

        results, selected = process_tool_calls(
            response,
            instructions
        )

        self.assertEqual(results, [])
        self.assertEqual(selected, instructions)