from typing import TypedDict, Literal

from enums.equipment_slot import EquipmentSlot


class EquipmentSuccess(TypedDict):
    success: Literal[True]
    item: str
    slot: EquipmentSlot


class EquipmentFailure(TypedDict):
    success: Literal[False]
    message: str


type EquipmentResult = EquipmentSuccess | EquipmentFailure