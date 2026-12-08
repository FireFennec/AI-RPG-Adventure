DEFAULT_STATS: dict[str, int | float] = {
    "max_hp": 100,
    "current_hp": 100,
    "max_mp": 50,
    "current_mp": 50,

    "physical_damage": 10,
    "magical_damage": 10,
    "attack_speed": 1.0,

    "physical_defense": 5,
    "magical_defense": 5,
    "dodge": 5,
    "status_resistance": 5,

    "carrying_capacity": 50,

    "charisma": 10,
    "perception": 10
}


def get_default_stats() -> dict[str, int | float]:
    return DEFAULT_STATS.copy()


def migrate_stats(stats: dict) -> dict:
    if not isinstance(stats, dict):
        raise ValueError("Invalid character statistics.")

    migrated_stats = get_default_stats()
    migrated_stats.update(stats)

    return migrated_stats