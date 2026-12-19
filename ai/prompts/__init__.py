from ai.prompts.base import (
    BASE_INSTRUCTIONS,
    RESULT_INSTRUCTIONS,
    NEUTRAL_INSTRUCTIONS
)
from ai.prompts.character import CHARACTER_INSTRUCTIONS
from ai.prompts.equipment import EQUIPMENT_INSTRUCTIONS
from ai.prompts.merchant import MERCHANT_INSTRUCTIONS


instructions = "\n" + "\n\n".join([
    BASE_INSTRUCTIONS.strip(),
    CHARACTER_INSTRUCTIONS.strip(),
    EQUIPMENT_INSTRUCTIONS.strip(),
    MERCHANT_INSTRUCTIONS.strip(),
    RESULT_INSTRUCTIONS.strip()
]) + "\n"

character_instructions = (
    instructions
    + "\n"
    + NEUTRAL_INSTRUCTIONS
)