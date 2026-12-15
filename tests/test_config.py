"""Тесты конфигурации и fallback-инициализации звука."""

import builtins
import importlib
import unittest
from unittest.mock import patch

import config


class TestConfig(unittest.TestCase):
    def test_constants_and_mappings(self) -> None:
        self.assertEqual(set(config.DIRS.keys()), {"w", "s", "a", "d"})
        self.assertEqual(set(config.ARROWS.keys()), {b"H", b"P", b"K", b"M"})
        self.assertEqual(set(config.MAP_NAMES.keys()), {1, 2, 3, 4})
        self.assertGreater(config.WOLF_INTERVAL_SEC, 0)
        self.assertGreater(config.FRAME_DELAY_SEC, 0)
        self.assertEqual(config.BENCHMARK_REPEATS_MAP4, 300)
        self.assertGreater(config.BEEP_FREQ_HZ, 0)
        self.assertGreater(config.BEEP_DURATION_MS, 0)

    def test_has_sound_fallback_when_winsound_missing(self) -> None:
        real_import = builtins.__import__

        def fake_import(name, globals=None, locals=None, fromlist=(), level=0):
            if name == "winsound":
                raise ImportError("No module named 'winsound'")
            return real_import(name, globals, locals, fromlist, level)

        try:
            with patch("builtins.__import__", side_effect=fake_import):
                reloaded = importlib.reload(config)
                self.assertFalse(reloaded.HAS_SOUND)
        finally:
            importlib.reload(config)


if __name__ == "__main__":
    unittest.main()
