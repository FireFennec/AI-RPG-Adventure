import unittest

from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from game.character import load_character, save_character
from game.inventory import migrate_inventory
from game.items import load_items
from game.stats import get_default_stats, migrate_stats
from game.merchant import buy_item, sell_item

from models.character import CharacterData
from storage.json_storage import save_json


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
            "stats": get_default_stats()
        }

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
                "description": "A sword."
            }
        ])

        with patch("game.items.ITEMS_FILE", path):
            with self.assertRaises(ValueError):
                load_items()

    def test_legacy_inventory(self) -> None:
        inventory = migrate_inventory([
            "simple bow",
            "simple bow"
        ])

        self.assertEqual(inventory, [
            {"item_id": 2, "quantity": 2}
        ])

    def test_duplicate_inventory(self) -> None:
        with self.assertRaises(ValueError):
            migrate_inventory([
                {"item_id": 2, "quantity": 1},
                {"item_id": 2, "quantity": 3}
            ])

    def test_unknown_inventory_item(self) -> None:
        with self.assertRaises(ValueError):
            migrate_inventory([
                {"item_id": 999, "quantity": 1}
            ])

    def test_empty_stats(self) -> None:
        self.assertEqual(
            migrate_stats({}),
            get_default_stats()
        )

    def test_partial_stats(self) -> None:
        stats = migrate_stats({"current_hp": 75})

        self.assertEqual(stats["current_hp"], 75)
        self.assertEqual(stats["max_hp"], 100)

    def test_invalid_hp(self) -> None:
        with self.assertRaises(ValueError):
            migrate_stats({"current_hp": 150})

    def test_invalid_stat_type(self) -> None:
        with self.assertRaises(ValueError):
            migrate_stats({"charisma": "twenty"})

    def test_extreme_attack_speed(self) -> None:
        with self.assertRaises(ValueError):
            migrate_stats({"attack_speed": 10**1000})

    def test_missing_character(self) -> None:
        self.assertIsNone(load_character())

    def test_valid_character(self) -> None:
        save_character(self.character)

        self.assertEqual(
            load_character(),
            self.character
        )

    def test_legacy_character(self) -> None:
        save_json(self.character_file, {
            "name": "Legacy Character",
            "level": 1,
            "gold": 50,
            "inventory": ["simple bow"]
        })

        expected: CharacterData = {
            "name": "Legacy Character",
            "level": 1,
            "gold": 50,
            "inventory": [
                {"item_id": 2, "quantity": 1}
            ],
            "stats": get_default_stats()
        }

        self.assertEqual(load_character(), expected)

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


if __name__ == "__main__":
    unittest.main()