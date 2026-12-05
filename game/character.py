import json
from config import CHARACTER_FILE


def load_character() -> dict:
    if not CHARACTER_FILE.is_file():
        return {}

    with CHARACTER_FILE.open("r", encoding="utf-8") as read_file:
        return json.load(read_file)


def save_character(character: dict) -> None:
    with CHARACTER_FILE.open("w", encoding="utf-8") as write_file:
        json.dump(character, write_file, indent=4, ensure_ascii=False)


def show_info() -> dict:
    return load_character()