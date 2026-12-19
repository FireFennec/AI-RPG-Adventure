from pathlib import Path
from unittest.mock import patch

from game.items import load_items
from storage.json_storage import save_json
from validation.items import validate_weight
from tests.fixtures import CharacterTestCase


class ItemTests(CharacterTestCase):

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
