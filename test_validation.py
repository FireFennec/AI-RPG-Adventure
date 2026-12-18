import unittest

from decimal import Decimal
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from game.equipment import get_default_equipment

from game.character import load_character, save_character, show_info
from game.inventory import (
    add_item,
    get_inventory_weight,
    get_remaining_capacity,
    can_carry_item
)
from game.items import load_items
from game.stats import get_default_stats
from game.merchant import buy_item, sell_item

from models.character import CharacterData
from models.inventory import InventoryEntry

from storage.json_storage import save_json

from validation.inventory import validate_inventory
from validation.items import validate_weight
from validation.stats import validate_stats


class ValidationTests(unittest.TestCase):

    def setUp(self) -> None:
        self.temp = TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)

        self.character_file = (
            Path(self.temp.name) / "character.json"
        )

        patcher = patch(
            "game.character.CHARACTER_FILE",
            self.character_file
        )

        patcher.start()
        self.addCleanup(patcher.stop)

        self.character: CharacterData = {
            "name": "Test Character",
            "level": 1,
            "gold": 100,
            "inventory": [],
            "stats": get_default_stats(),
            "equipment": get_default_equipment()
        }

    # Item validation

    def test_valid_catalog(self) -> None:
        self.assertTrue(load_items())

    def test_invalid_catalog(self) -> None:
        path = Path(self.temp.name) / "items.json"

        save_json(path, [
            {
                "id": 1,
                "name": "Sword",
                "category": "weapon",
                "price": -10,
                "weight": 2.5,
                "description": "A sword.",
                "equipment_slots": [
                    "primary_weapon",
                    "secondary_weapon"
                ],
                "required_hands": 1
            }
        ])

        with patch("game.items.ITEMS_FILE", path):
            with self.assertRaises(ValueError):
                load_items()

    def test_valid_item_weight(self) -> None:
        self.assertEqual(validate_weight(2.5), 2.5)
        self.assertEqual(validate_weight(2), 2.0)
        self.assertEqual(validate_weight(0), 0.0)

    def test_invalid_item_weight(self) -> None:
        invalid_weights = [
            -1,
            "2.5",
            True,
            None,
            float("inf"),
            float("nan"),
            10**1000
        ]

        for weight in invalid_weights:
            with self.subTest(weight=weight):
                with self.assertRaises(ValueError):
                    validate_weight(weight)

    # Inventory validation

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

    # Statistics validation

    def test_valid_stats(self) -> None:
        stats = get_default_stats()

        self.assertEqual(validate_stats(stats), stats)

    def test_missing_stats(self) -> None:
        with self.assertRaises(ValueError):
            validate_stats({})

    def test_invalid_hp(self) -> None:
        with self.assertRaises(ValueError):
            validate_stats({
                **get_default_stats(),
                "current_hp": 150
            })

    def test_invalid_stat_type(self) -> None:
        with self.assertRaises(ValueError):
            validate_stats({
                **get_default_stats(),
                "charisma": "twenty"
            })

    def test_extreme_attack_speed(self) -> None:
        with self.assertRaises(ValueError):
            validate_stats({
                **get_default_stats(),
                "attack_speed": 10**1000
            })

    # Character validation

    def test_missing_character(self) -> None:
        self.assertIsNone(load_character())

    def test_valid_character(self) -> None:
        save_character(self.character)

        self.assertEqual(
            load_character(),
            self.character
        )

    def test_invalid_character_loading(self) -> None:
        save_json(self.character_file, {
            **self.character,
            "gold": -50
        })

        with self.assertRaises(ValueError):
            load_character()

    def test_invalid_character_saving(self) -> None:
        save_character(self.character)

        invalid_character = self.character.copy()
        invalid_character["gold"] = -50

        with self.assertRaises(ValueError):
            save_character(invalid_character)

        self.assertEqual(
            load_character(),
            self.character
        )

    def test_empty_character_file(self) -> None:
        save_json(self.character_file, {})

        with self.assertRaises(ValueError):
            load_character()

    # Inventory weight and carrying capacity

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

    # Character overview

    def test_character_overview_weight(self) -> None:
        self.character["inventory"] = [
            {"item_id": 1, "quantity": 2},
            {"item_id": 4, "quantity": 1}
        ]

        save_character(self.character)

        overview = show_info()
        assert overview is not None

        self.assertEqual(overview["inventory_weight"], 11.0)
        self.assertEqual(overview["carrying_capacity"], 50)
        self.assertEqual(overview["remaining_capacity"], 39.0)

    # Merchant transactions

    def test_merchant_transactions(self) -> None:
        save_character(self.character)

        purchase = buy_item("simple bow")

        self.assertTrue(purchase["success"])

        character = load_character()
        assert character is not None

        self.assertEqual(character["gold"], 90)
        self.assertEqual(character["inventory"], [
            {"item_id": 2, "quantity": 1}
        ])

        sale = sell_item("simple bow")

        self.assertTrue(sale["success"])

        character = load_character()
        assert character is not None

        self.assertEqual(character["gold"], 95)
        self.assertEqual(character["inventory"], [])

    def test_purchase_exceeds_capacity(self) -> None:
        self.character["inventory"] = [
            {"item_id": 4, "quantity": 8}
        ]

        save_character(self.character)

        purchase = buy_item("wooden shield")

        self.assertFalse(purchase["success"])

        self.assertEqual(
            load_character(),
            self.character
        )

    def test_selling_frees_capacity(self) -> None:
        self.character["inventory"] = [
            {"item_id": 4, "quantity": 8}
        ]

        save_character(self.character)

        self.assertFalse(
            buy_item("wooden shield")["success"]
        )

        self.assertTrue(
            sell_item("wooden great sword")["success"]
        )

        self.assertTrue(
            buy_item("wooden shield")["success"]
        )

        character = load_character()
        assert character is not None

        self.assertEqual(
            get_inventory_weight(character["inventory"]),
            Decimal("46")
        )

        self.assertEqual(character["gold"], 107)


if __name__ == "__main__":
    unittest.main()
