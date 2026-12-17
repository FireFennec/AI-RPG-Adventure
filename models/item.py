from typing import TypedDict


class ItemData(TypedDict):
    id: int
    name: str
    category: str
    price: int
    weight: float
    description: str