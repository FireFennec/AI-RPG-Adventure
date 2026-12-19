from openai.types.responses import FunctionToolParam

from ai.tools.parameters import EMPTY_PARAMETERS


SHOW_CHARACTER_TOOL = FunctionToolParam(
    type="function",
    name="show_character",
    description=(
        "Returns current character information, including "
        "name, level, gold, detailed inventory, inventory weight, "
        "equipment weight, total weight and carrying capacity. "
        "Does not include character statistics or equipment details."
    ),
    parameters=EMPTY_PARAMETERS,
    strict=True
)


SHOW_CHARACTER_STATS_TOOL = FunctionToolParam(
    type="function",
    name="show_character_stats",
    description=(
        "Returns the current character statistics. "
        "Use only when the player explicitly requests "
        "an overview of character statistics."
    ),
    parameters=EMPTY_PARAMETERS,
    strict=True
)