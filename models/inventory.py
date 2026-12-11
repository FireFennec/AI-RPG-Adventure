from typing import TypedDict

from models.item import ItemData


class InventoryEntry(TypedDict):
    item_id: int
    quantity: int


class DetailedInventoryEntry(ItemData):
    quantity: int