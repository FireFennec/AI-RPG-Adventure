from pathlib import Path

# OpenAI configuration
AI_MODEL = "gpt-4.1-mini"
MAX_HISTORY_MESSAGES = 10
MAX_TOOL_ROUNDS = 5
MAX_OUTPUT_TOKENS = 500

# Project paths
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"

# Data files
HISTORY_FILE = DATA_DIR / "history.json"
CHARACTER_FILE = DATA_DIR / "character.json"
ITEMS_FILE = DATA_DIR / "items.json"