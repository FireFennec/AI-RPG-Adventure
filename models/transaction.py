from typing import TypedDict, Literal


class TransactionSuccess(TypedDict):
    success: Literal[True]
    item: str
    price: int
    remaining_gold: int


class TransactionFailure(TypedDict):
    success: Literal[False]
    message: str


type TransactionResult = TransactionSuccess | TransactionFailure