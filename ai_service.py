import openai
from tools import tools
from prompts import instructions
from tool_handler import process_tool_calls


def generate_response(client: openai.OpenAI, history: list) -> str:
    selected_instructions = instructions
    recent_history = history[-10:]

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=recent_history,
        instructions=selected_instructions,
        tools=tools
    )

    while True:
        function_results, selected_instructions = process_tool_calls(
            response,
            selected_instructions
        )

        if not function_results:
            break

        response = client.responses.create(
            model="gpt-4.1-mini",
            previous_response_id=response.id,
            input=function_results,
            instructions=selected_instructions,
            tools=tools
        )

    return response.output_text