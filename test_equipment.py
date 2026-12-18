import unittest

from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from decimal import Decimal

from game.character import (
    load_character,
    save_character,
    show_info
)
from game.equipment import (
    get_default_equipment,
    equip_item,
    unequip_item,
    show_equipment
)
from game.inventory import (
    get_equipment_weight,
    get_total_weight
)
from game.items import load_items
from game.merchant import buy_item, sell_item
from game.stats import get_default_stats

from models.character import CharacterData

from validation.equipment import validate_equipment


class EquipmentTests(unittest.TestCase):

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
            "inventory": [
                {"item_id": 1, "quantity": 2},
                {"item_id": 2, "quantity": 1},
                {"item_id": 3, "quantity": 1},
                {"item_id": 4, "quantity": 1}
            ],
            "stats": get_default_stats(),
            "equipment": get_default_equipment()
        }

        save_character(self.character)

    # Equipment validation

    def test_default_equipment(self) -> None:
        equipment = get_default_equipment()

        self.assertEqual(len(equipment), 8)
        self.assertTrue(
            all(value is None for value in equipment.values())
        )

    def test_independent_default_equipment(self) -> None:
        first = get_default_equipment()
        second = get_default_equipment()

        first["primary_weapon"] = 1

        self.assertIsNone(second["primary_weapon"])

    def test_invalid_equipment_slots(self) -> None:
        with self.assertRaises(ValueError):
            validate_equipment({}, load_items())

    def test_unknown_equipped_item(self) -> None:
        equipment = get_default_equipment()
        equipment["primary_weapon"] = 999

        with self.assertRaises(ValueError):
            validate_equipment(equipment, load_items())

    def test_incompatible_equipment_slot(self) -> None:
        equipment = get_default_equipment()
        equipment["helmet"] = 1

        with self.assertRaises(ValueError):
            validate_equipment(equipment, load_items())

    def test_secondary_without_primary(self) -> None:
        equipment = get_default_equipment()
        equipment["secondary_weapon"] = 3

        with self.assertRaises(ValueError):
            validate_equipment(equipment, load_items())

    def test_invalid_weapon_combination(self) -> None:
        equipment = get_default_equipment()
        equipment["primary_weapon"] = 4
        equipment["secondary_weapon"] = 3

        with self.assertRaises(ValueError):
            validate_equipment(equipment, load_items())

    # Equipping

    def test_equip_primary_weapon(self) -> None:
        result = equip_item(
            "wooden short sword",
            "primary_weapon"
        )

        self.assertTrue(result["success"])

        character = load_character()
        assert character is not None

        self.assertEqual(
            character["equipment"]["primary_weapon"],
            1
        )

        self.assertIn(
            {"item_id": 1, "quantity": 1},
            character["inventory"]
        )

    def test_equip_shield(self) -> None:
        self.assertTrue(
            equip_item(
                "wooden short sword",
                "primary_weapon"
            )["success"]
        )

        self.assertTrue(
            equip_item(
                "wooden shield",
                "secondary_weapon"
            )["success"]
        )

        character = load_character()
        assert character is not None

        self.assertEqual(
            character["equipment"]["secondary_weapon"],
            3
        )

    def test_dual_wielding(self) -> None:
        self.assertTrue(
            equip_item(
                "wooden short sword",
                "primary_weapon"
            )["success"]
        )

        self.assertTrue(
            equip_item(
                "wooden short sword",
                "secondary_weapon"
            )["success"]
        )

        character = load_character()
        assert character is not None

        self.assertEqual(
            character["equipment"]["primary_weapon"],
            1
        )

        self.assertEqual(
            character["equipment"]["secondary_weapon"],
            1
        )

        self.assertFalse(
            any(
                entry["item_id"] == 1
                for entry in character["inventory"]
            )
        )

    def test_equip_two_handed_weapon(self) -> None:
        self.assertTrue(
            equip_item(
                "wooden great sword",
                "primary_weapon"
            )["success"]
        )

        before = load_character()

        self.assertFalse(
            equip_item(
                "wooden shield",
                "secondary_weapon"
            )["success"]
        )

        self.assertEqual(load_character(), before)

    def test_equip_occupied_slot(self) -> None:
        self.assertTrue(
            equip_item(
                "wooden short sword",
                "primary_weapon"
            )["success"]
        )

        before = load_character()

        self.assertFalse(
            equip_item(
                "wooden great sword",
                "primary_weapon"
            )["success"]
        )

        self.assertEqual(load_character(), before)

    def test_equip_unowned_item(self) -> None:
        self.character["inventory"] = []
        save_character(self.character)

        self.assertFalse(
            equip_item(
                "wooden short sword",
                "primary_weapon"
            )["success"]
        )

        self.assertEqual(load_character(), self.character)

    def test_equip_invalid_slot(self) -> None:
        self.assertFalse(
            equip_item(
                "wooden short sword",
                "invalid_slot"
            )["success"]
        )

        self.assertEqual(load_character(), self.character)

    def test_equip_incompatible_slot(self) -> None:
        self.assertFalse(
            equip_item(
                "wooden short sword",
                "helmet"
            )["success"]
        )

        self.assertEqual(load_character(), self.character)

    # Unequipping

    def test_unequip_item(self) -> None:
        self.assertTrue(
            equip_item(
                "wooden short sword",
                "primary_weapon"
            )["success"]
        )

        self.assertTrue(
            unequip_item("primary_weapon")["success"]
        )

        self.assertEqual(
            load_character(),
            self.character
        )

    def test_unequip_empty_slot(self) -> None:
        self.assertFalse(
            unequip_item("helmet")["success"]
        )

        self.assertEqual(load_character(), self.character)

    def test_unequip_primary_with_secondary(self) -> None:
        self.assertTrue(
            equip_item(
                "wooden short sword",
                "primary_weapon"
            )["success"]
        )

        self.assertTrue(
            equip_item(
                "wooden shield",
                "secondary_weapon"
            )["success"]
        )

        before = load_character()

        self.assertFalse(
            unequip_item("primary_weapon")["success"]
        )

        self.assertEqual(load_character(), before)

        self.assertTrue(
            unequip_item("secondary_weapon")["success"]
        )

        self.assertTrue(
            unequip_item("primary_weapon")["success"]
        )

    # Weight and carrying capacity

    def test_equipment_weight(self) -> None:
        equipment = get_default_equipment()

        equipment["primary_weapon"] = 1
        equipment["secondary_weapon"] = 3

        self.assertEqual(
            get_equipment_weight(equipment),
            Decimal("6.5")
        )

    def test_total_weight_unchanged(self) -> None:
        original_weight = get_total_weight(
            self.character["inventory"],
            self.character["equipment"]
        )

        self.assertTrue(
            equip_item(
                "wooden short sword",
                "primary_weapon"
            )["success"]
        )

        character = load_character()
        assert character is not None

        self.assertEqual(
            get_total_weight(
                character["inventory"],
                character["equipment"]
            ),
            original_weight
        )

        self.assertTrue(
            unequip_item("primary_weapon")["success"]
        )

        character = load_character()
        assert character is not None

        self.assertEqual(
            get_total_weight(
                character["inventory"],
                character["equipment"]
            ),
            original_weight
        )

    def test_unequip_while_overloaded(self) -> None:
        self.character["stats"]["carrying_capacity"] = 1
        save_character(self.character)

        self.assertTrue(
            equip_item(
                "wooden short sword",
                "primary_weapon"
            )["success"]
        )

        self.assertTrue(
            unequip_item("primary_weapon")["success"]
        )

        self.assertEqual(load_character(), self.character)

    # Merchant integration

    def test_cannot_sell_equipped_item(self) -> None:
        self.assertTrue(
            equip_item(
                "simple bow",
                "primary_weapon"
            )["success"]
        )

        before = load_character()

        self.assertFalse(
            sell_item("simple bow")["success"]
        )

        self.assertEqual(load_character(), before)

    def test_sell_spare_equipped_item(self) -> None:
        self.assertTrue(
            equip_item(
                "wooden short sword",
                "primary_weapon"
            )["success"]
        )

        self.assertTrue(
            sell_item("wooden short sword")["success"]
        )

        character = load_character()
        assert character is not None

        self.assertEqual(character["gold"], 110)

        self.assertEqual(
            character["equipment"]["primary_weapon"],
            1
        )

    def test_equipment_limits_purchase(self) -> None:
        self.character["inventory"] = [
            {"item_id": 4, "quantity": 7},
            {"item_id": 1, "quantity": 2},
            {"item_id": 2, "quantity": 1}
        ]

        save_character(self.character)

        self.assertTrue(
            equip_item(
                "wooden short sword",
                "primary_weapon"
            )["success"]
        )

        before = load_character()

        self.assertFalse(
            buy_item("wooden shield")["success"]
        )

        self.assertEqual(load_character(), before)

    # Equipment overview

    def test_equipment_overview(self) -> None:
        self.assertTrue(
            equip_item(
                "wooden short sword",
                "primary_weapon"
            )["success"]
        )

        overview = show_equipment()
        assert overview is not None

        primary = overview["primary_weapon"]
        assert primary is not None

        self.assertEqual(
            primary["name"],
            "wooden short sword"
        )

        self.assertIsNone(overview["secondary_weapon"])
        self.assertEqual(overview["equipment_weight"], 2.5)

    def test_character_overview_total_weight(self) -> None:
        self.assertTrue(
            equip_item(
                "wooden short sword",
                "primary_weapon"
            )["success"]
        )

        overview = show_info()
        assert overview is not None

        self.assertEqual(overview["inventory_weight"], 14.0)
        self.assertEqual(overview["equipment_weight"], 2.5)
        self.assertEqual(overview["total_weight"], 16.5)
        self.assertEqual(overview["remaining_capacity"], 33.5)


if __name__ == "__main__":
    unittest.main()