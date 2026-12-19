"""Тесты функции io_handler.init_console()."""

import unittest
from unittest.mock import patch

import io_handler


class TestInitConsole(unittest.TestCase):
    def test_init_console_enables_ansi(self) -> None:
        with patch("io_handler.os.name", "nt"), patch("io_handler.os.system") as system, patch(
            "io_handler.sys.stdout"
        ) as output, patch("io_handler.sys.stderr"):
            io_handler.init_console()
            system.assert_called_once_with("")
            output.reconfigure.assert_called_once_with(encoding="utf-8")


if __name__ == "__main__":
    unittest.main()
