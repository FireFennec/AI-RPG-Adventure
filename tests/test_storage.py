from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase

from storage.json_storage import load_json, save_json


class StorageTests(TestCase):

    def setUp(self) -> None:
        super().setUp()

        self.temp = TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)

        self.path = Path(self.temp.name) / "test.json"

    def test_missing_file(self) -> None:
        self.assertEqual(load_json(self.path, {}), {})
        self.assertEqual(load_json(self.path, []), [])

    def test_dictionary(self) -> None:
        data = {"gold": 100}

        save_json(self.path, data)

        self.assertEqual(
            load_json(self.path, {}),
            data
        )

    def test_list(self) -> None:
        data = ["sword", "shield"]

        save_json(self.path, data)

        self.assertEqual(
            load_json(self.path, []),
            data
        )

    def test_invalid_data_type(self) -> None:
        save_json(self.path, ["sword", "shield"])

        with self.assertRaises(ValueError):
            load_json(self.path, {})

    def test_corrupted_json(self) -> None:
        self.path.write_text(
            "{invalid json",
            encoding="utf-8"
        )

        with self.assertRaises(ValueError):
            load_json(self.path, {})

    def test_atomic_write_protection(self) -> None:
        original_data = {"gold": 100}

        save_json(self.path, original_data)

        with self.assertRaises(TypeError):
            save_json(self.path, {"invalid": object()})

        self.assertEqual(
            load_json(self.path, {}),
            original_data
        )

    def test_temporary_file_cleanup(self) -> None:
        save_json(self.path, {"gold": 100})

        self.assertFalse(
            list(Path(self.temp.name).glob("*.tmp"))
        )

        with self.assertRaises(TypeError):
            save_json(self.path, {"invalid": object()})

        self.assertFalse(
            list(Path(self.temp.name).glob("*.tmp"))
        )