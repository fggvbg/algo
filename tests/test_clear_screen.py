"""Тесты функции io_handler.clear_screen()."""

import unittest
from unittest.mock import patch

import io_handler


class TestClearScreen(unittest.TestCase):
    def test_clear_screen_windows(self) -> None:
        with patch("io_handler.os.name", "nt"), patch("io_handler.os.system") as system, patch(
            "io_handler.sys.stdout.isatty", return_value=True
        ):
            io_handler.clear_screen()
            system.assert_called_once_with("cls")

    def test_clear_screen_posix(self) -> None:
        with patch("io_handler.os.name", "posix"), patch("io_handler.sys.stdout") as output:
            io_handler.clear_screen()
            output.write.assert_called_once_with("\033[2J\033[H")


if __name__ == "__main__":
    unittest.main()
