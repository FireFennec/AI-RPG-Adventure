from typing import TypedDict

from models.inventory import InventoryEntry, DetailedInventoryEntry
from models.stats import CharacterStats


class CharacterBase(TypedDict):
    name: str
    level: int
    gold: int


class CharacterData(CharacterBase):
    inventory: list[InventoryEntry]
    stats: CharacterStats


class CharacterOverview(CharacterBase):
    inventory: list[DetailedInventoryEntry]
    inventory_weight: float
    carrying_capacity: int
    remaining_capacity: float