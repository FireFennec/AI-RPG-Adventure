from game.character import load_character, save_character, show_info
from storage.json_storage import save_json
from tests.fixtures import CharacterTestCase


class CharacterTests(CharacterTestCase):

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
