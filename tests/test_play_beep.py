"""Тесты функции io_handler.play_beep()."""

import unittest
from types import SimpleNamespace
from unittest.mock import MagicMock, patch

import io_handler


class TestPlayBeep(unittest.TestCase):
    def test_play_beep_enabled(self) -> None:
        fake_winsound = SimpleNamespace(Beep=MagicMock())
        with patch("io_handler.HAS_SOUND", True), patch.object(
            io_handler, "winsound", fake_winsound, create=True
        ):
            io_handler.play_beep()
            fake_winsound.Beep.assert_called_once_with(
                io_handler.BEEP_FREQ_HZ, io_handler.BEEP_DURATION_MS
            )

    def test_play_beep_disabled(self) -> None:
        fake_winsound = SimpleNamespace(Beep=MagicMock())
        with patch("io_handler.HAS_SOUND", False), patch.object(
            io_handler, "winsound", fake_winsound, create=True
        ):
            io_handler.play_beep()
            fake_winsound.Beep.assert_not_called()


if __name__ == "__main__":
    unittest.main()
