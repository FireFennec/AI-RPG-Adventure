from typing import TypedDict


class CharacterStats(TypedDict):
    max_hp: int
    current_hp: int
    max_mp: int
    current_mp: int

    physical_damage: int
    magical_damage: int
    attack_speed: float

    physical_defense: int
    magical_defense: int
    dodge: int
    status_resistance: int

    carrying_capacity: int

    charisma: int
    perception: int