from typing import TypedDict, Literal

from enums.equipment_slot import EquipmentSlot


class ItemData(TypedDict):
    id: int
    name: str
    category: str
    price: int
    weight: float
    description: str
    equipment_slots: list[EquipmentSlot]
    required_hands: Literal[0, 1, 2]