from decimal import Decimal
from unittest import TestCase

from game.equipment import get_default_equipment
from game.items import load_items
from game.inventory import (
    add_item,
    get_inventory_weight,
    get_remaining_capacity,
    can_carry_item
)
from models.inventory import InventoryEntry
from validation.inventory import validate_inventory


class InventoryTests(TestCase):

    def test_duplicate_inventory(self) -> None:
        with self.assertRaises(ValueError):
            validate_inventory([
                {"item_id": 2, "quantity": 1},
                {"item_id": 2, "quantity": 3}
            ], load_items())

    def test_unknown_inventory_item(self) -> None:
        with self.assertRaises(ValueError):
            validate_inventory([
                {"item_id": 999, "quantity": 1}
            ], load_items())

    def test_empty_inventory_weight(self) -> None:
        self.assertEqual(
            get_inventory_weight([]),
            Decimal("0")
        )

    def test_inventory_weight(self) -> None:
        inventory: list[InventoryEntry] = [
            {"item_id": 1, "quantity": 2},
            {"item_id": 2, "quantity": 3},
            {"item_id": 3, "quantity": 1},
            {"item_id": 4, "quantity": 2}
        ]

        self.assertEqual(
            get_inventory_weight(inventory),
            Decimal("25.5")
        )

    def test_remaining_capacity(self) -> None:
        inventory: list[InventoryEntry] = [
            {"item_id": 4, "quantity": 5}
        ]

        self.assertEqual(
            get_remaining_capacity(
                inventory, 50, get_default_equipment()
            ),
            Decimal("20")
        )

    def test_overloaded_inventory(self) -> None:
        inventory: list[InventoryEntry] = [
            {"item_id": 4, "quantity": 9}
        ]

        self.assertEqual(
            get_remaining_capacity(
                inventory, 50, get_default_equipment()
            ),
            Decimal("-4")
        )

        self.assertFalse(
            can_carry_item(
                inventory, 50, 2, get_default_equipment()
            )
        )

    def test_exact_carrying_capacity(self) -> None:
        inventory: list[InventoryEntry] = [
            {"item_id": 4, "quantity": 8}
        ]

        self.assertTrue(
            can_carry_item(
                inventory, 50, 2, get_default_equipment()
            )
        )

        self.assertTrue(
            add_item(
                inventory, 50, 2, get_default_equipment()
            )
        )

        self.assertEqual(
            get_inventory_weight(inventory),
            Decimal("49.5")
        )

        exact_inventory: list[InventoryEntry] = [
            {"item_id": 1, "quantity": 19}
        ]

        self.assertTrue(
            add_item(
                exact_inventory, 50, 1, get_default_equipment()
            )
        )

        self.assertEqual(
            get_inventory_weight(exact_inventory),
            Decimal("50")
        )

    def test_exceeded_carrying_capacity(self) -> None:
        inventory: list[InventoryEntry] = [
            {"item_id": 4, "quantity": 8}
        ]

        self.assertFalse(
            add_item(
                inventory, 50, 3, get_default_equipment()
            )
        )

        self.assertEqual(inventory, [
            {"item_id": 4, "quantity": 8}
        ])

    def test_add_multiple_items(self) -> None:
        inventory: list[InventoryEntry] = []

        self.assertTrue(
            add_item(
                inventory,
                50,
                1,
                get_default_equipment(),
                quantity=4
            )
        )

        self.assertEqual(inventory, [
            {"item_id": 1, "quantity": 4}
        ])

        self.assertEqual(
            get_inventory_weight(inventory),
            Decimal("10")
        )

    def test_reject_multiple_items(self) -> None:
        inventory: list[InventoryEntry] = []

        self.assertFalse(
            add_item(
                inventory,
                50,
                4,
                get_default_equipment(),
                quantity=9
            )
        )

        self.assertEqual(inventory, [])

    def test_invalid_item_quantity(self) -> None:
        with self.assertRaises(ValueError):
            add_item(
                [],
                50,
                1,
                get_default_equipment(),
                quantity=0
            )

    def test_unknown_item_acquisition(self) -> None:
        with self.assertRaises(ValueError):
            add_item(
                [], 50, 999, get_default_equipment()
            )
