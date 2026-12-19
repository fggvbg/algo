"""Проверки настроек и обнаружения звукового модуля."""

import runpy
import sys
import unittest
from unittest.mock import patch

import config


class TestConfig(unittest.TestCase):
    def test_dirs_wasd(self) -> None:
        expected = {"w": (0, -1), "s": (0, 1), "a": (-1, 0), "d": (1, 0)}
        self.assertEqual(config.DIRS, expected)

    def test_arrows_scan_codes(self) -> None:
        expected = {b"H": (0, -1), b"P": (0, 1), b"K": (-1, 0), b"M": (1, 0)}
        self.assertEqual(config.ARROWS, expected)

    def test_map_names_ids(self) -> None:
        self.assertEqual(set(config.MAP_NAMES), {1, 2, 3, 4})

    def test_wolf_interval_positive(self) -> None:
        self.assertGreater(config.WOLF_INTERVAL_SEC, 0)

    def test_frame_delay_positive(self) -> None:
        self.assertGreater(config.FRAME_DELAY_SEC, 0)

    def test_benchmark_repeats_map4_default(self) -> None:
        self.assertEqual(config.BENCHMARK_REPEATS_MAP4, 300)

    def test_beep_frequency_positive(self) -> None:
        self.assertGreater(config.BEEP_FREQ_HZ, 0)

    def test_beep_duration_positive(self) -> None:
        self.assertGreater(config.BEEP_DURATION_MS, 0)

    def test_has_sound_without_winsound(self) -> None:
        with patch.dict(sys.modules, winsound=None):
            self.assertFalse(runpy.run_module("config")["HAS_SOUND"])

    def test_has_sound_with_winsound(self) -> None:
        with patch.dict(sys.modules, winsound=object()):
            self.assertTrue(runpy.run_module("config")["HAS_SOUND"])


if __name__ == "__main__":
    unittest.main()
