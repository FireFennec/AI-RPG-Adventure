from unittest import TestCase

from game.stats import get_default_stats
from validation.stats import validate_stats


class StatsTests(TestCase):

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
