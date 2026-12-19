"""Тесты функции io_handler.keyboard_mode()."""

import sys
import unittest
from unittest.mock import MagicMock, patch

import io_handler


class TestKeyboardMode(unittest.TestCase):
    def setUp(self):
        self.termios = MagicMock()
        self.tty = MagicMock()
        for patcher in (
            patch.dict(sys.modules, termios=self.termios, tty=self.tty),
            patch("io_handler.sys.stdin", fileno=lambda: 7),
        ):
            self.addCleanup(patcher.stop)
            patcher.start()

    def test_keyboard_mode_windows_skips_terminal_setup(self) -> None:
        with patch("io_handler.os.name", "nt"), io_handler.keyboard_mode():
            self.tty.setcbreak.assert_not_called()
        self.termios.tcsetattr.assert_not_called()

    def test_keyboard_mode_posix_restores_settings(self) -> None:
        with patch("io_handler.os.name", "posix"), io_handler.keyboard_mode():
            self.termios.tcgetattr.assert_called_once_with(7)
            self.tty.setcbreak.assert_called_once_with(7, self.termios.TCSANOW)
            self.termios.tcsetattr.assert_not_called()
        self.termios.tcsetattr.assert_called_once_with(
            7, self.termios.TCSADRAIN, self.termios.tcgetattr.return_value
        )

    def test_keyboard_mode_posix_restores_after_interrupt(self) -> None:
        with patch("io_handler.os.name", "posix"), self.assertRaises(KeyboardInterrupt):
            with io_handler.keyboard_mode():
                raise KeyboardInterrupt
        self.termios.tcsetattr.assert_called_once_with(
            7, self.termios.TCSADRAIN, self.termios.tcgetattr.return_value
        )


if __name__ == "__main__":
    unittest.main()
