from math import isfinite

from models.stats import CharacterStats


def validate_integer(
    value: object,
    name: str,
    minimum: int = 0
) -> int:

    if type(value) is not int or value < minimum:
        raise ValueError(f"Invalid statistic: {name}")

    return value


def validate_attack_speed(value: object) -> float:
    if isinstance(value, bool):
        raise ValueError("Invalid statistic: attack_speed")

    if not isinstance(value, (int, float)):
        raise ValueError("Invalid statistic: attack_speed")

    try:
        speed = float(value)
    except OverflowError as error:
        raise ValueError(
            "Invalid statistic: attack_speed"
        ) from error

    if speed <= 0 or not isfinite(speed):
        raise ValueError("Invalid statistic: attack_speed")

    return speed


def validate_stats(data: object) -> CharacterStats:
    if not isinstance(data, dict):
        raise ValueError("Statistics must be a dictionary.")

    stats: CharacterStats = {
        "max_hp": validate_integer(
            data.get("max_hp"), "max_hp", 1
        ),
        "current_hp": validate_integer(
            data.get("current_hp"), "current_hp"
        ),
        "max_mp": validate_integer(
            data.get("max_mp"), "max_mp"
        ),
        "current_mp": validate_integer(
            data.get("current_mp"), "current_mp"
        ),
        "physical_damage": validate_integer(
            data.get("physical_damage"), "physical_damage"
        ),
        "magical_damage": validate_integer(
            data.get("magical_damage"), "magical_damage"
        ),
        "attack_speed": validate_attack_speed(
            data.get("attack_speed")
        ),
        "physical_defense": validate_integer(
            data.get("physical_defense"), "physical_defense"
        ),
        "magical_defense": validate_integer(
            data.get("magical_defense"), "magical_defense"
        ),
        "dodge": validate_integer(
            data.get("dodge"), "dodge"
        ),
        "status_resistance": validate_integer(
            data.get("status_resistance"), "status_resistance"
        ),
        "carrying_capacity": validate_integer(
            data.get("carrying_capacity"), "carrying_capacity"
        ),
        "charisma": validate_integer(
            data.get("charisma"), "charisma"
        ),
        "perception": validate_integer(
            data.get("perception"), "perception"
        )
    }

    if stats["current_hp"] > stats["max_hp"]:
        raise ValueError("Current HP exceeds maximum HP.")

    if stats["current_mp"] > stats["max_mp"]:
        raise ValueError("Current MP exceeds maximum MP.")

    return stats