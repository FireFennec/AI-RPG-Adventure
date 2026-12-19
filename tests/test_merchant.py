from decimal import Decimal

from game.character import load_character, save_character
from game.inventory import get_inventory_weight
from game.merchant import buy_item, sell_item
from tests.fixtures import CharacterTestCase


class MerchantTests(CharacterTestCase):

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
