from typing import TypedDict, Literal

from models.item import ItemData


type EquipmentSlotKey = Literal[
    "primary_weapon",
    "secondary_weapon",
    "body_armor",
    "pants",
    "boots",
    "gloves",
    "helmet",
    "shoulders"
]


class EquipmentData(TypedDict):
    primary_weapon: int | None
    secondary_weapon: int | None
    body_armor: int | None
    pants: int | None
    boots: int | None
    gloves: int | None
    helmet: int | None
    shoulders: int | None


class EquipmentOverview(TypedDict):
    primary_weapon: ItemData | None
    secondary_weapon: ItemData | None
    body_armor: ItemData | None
    pants: ItemData | None
    boots: ItemData | None
    gloves: ItemData | None
    helmet: ItemData | None
    shoulders: ItemData | None
    equipment_weight: float