from config import CHARACTER_FILE
from storage.json_storage import load_json, save_json

def load_character() -> dict:
    return load_json(CHARACTER_FILE, {})


def save_character(character: dict) -> None:
    save_json(CHARACTER_FILE, character)


def show_info() -> dict:
    return load_character()