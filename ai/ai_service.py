import openai

from openai.types.responses import (
    EasyInputMessageParam,
    ResponseInputParam
)

from ai.prompts import instructions
from ai.tool_handler import process_tool_calls
from ai.tool_registry import TOOL_REGISTRY

from config import (
    AI_MODEL,
    MAX_HISTORY_MESSAGES,
    MAX_TOOL_ROUNDS,
    MAX_OUTPUT_TOKENS
)


def generate_response(
    client: openai.OpenAI,
    history: list[EasyInputMessageParam]
) -> str:
    selected_instructions = instructions
    tools = TOOL_REGISTRY.get_tools()

    recent_history: ResponseInputParam = list(
        history[-MAX_HISTORY_MESSAGES:]
    )

    response = client.responses.create(
        model=AI_MODEL,
        input=recent_history,
        instructions=selected_instructions,
        tools=tools,
        max_output_tokens=MAX_OUTPUT_TOKENS
    )

    tool_rounds = 0

    while True:
        if response.status == "incomplete":
            details = response.incomplete_details
            reason = details.reason if details else None

            if reason == "max_output_tokens":
                return (
                    "Byl dosažen maximální počet výstupních tokenů. "
                    "Zkus požadavek zjednodušit."
                )

            if reason == "content_filter":
                return "Odpověď byla omezena obsahovým filtrem."

            return "Zpracování bylo ukončeno kvůli neúplné odpovědi AI."

        has_tool_calls = any(
            output.type == "function_call"
            for output in response.output
        )

        if not has_tool_calls:
            return response.output_text

        if tool_rounds >= MAX_TOOL_ROUNDS:
            return (
                f"Byl dosažen maximální počet kol vykonávání nástrojů "
                f"({MAX_TOOL_ROUNDS}). Zpracování bylo ukončeno. "
                "Již provedené herní akce zůstávají zachovány."
            )

        function_results, selected_instructions = process_tool_calls(
            response,
            selected_instructions
        )

        tool_input: ResponseInputParam = list(function_results)

        response = client.responses.create(
            model=AI_MODEL,
            previous_response_id=response.id,
            input=tool_input,
            instructions=selected_instructions,
            tools=tools,
            max_output_tokens=MAX_OUTPUT_TOKENS
        )

        tool_rounds += 1