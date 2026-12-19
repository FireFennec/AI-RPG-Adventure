from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch

from game.equipment import get_default_equipment
from game.stats import get_default_stats
from models.character import CharacterData


class CharacterTestCase(TestCase):

    def setUp(self) -> None:
        super().setUp()

        self.temp = TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)

        self.character_file = Path(self.temp.name) / "character.json"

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