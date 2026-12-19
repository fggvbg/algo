"""Тесты функции io_handler.poll_key()."""

import unittest
from types import SimpleNamespace
from unittest.mock import patch

import io_handler


class TestPollKey(unittest.TestCase):
    def test_poll_key_no_msvcrt(self) -> None:
        with patch("io_handler.msvcrt", None), patch("io_handler.os.name", "posix"), patch(
            "io_handler.sys.stdin"
        ), patch("io_handler.select", return_value=([0], [], [])), patch(
            "io_handler.os.read", side_effect=[b"\x1b", b"[", b"A"]
        ):
            self.assertEqual(io_handler.poll_key(), ("move", (0, -1)))

    def test_poll_key_idle(self) -> None:
        idle_msvcrt = SimpleNamespace(kbhit=lambda: False)
        with patch("io_handler.msvcrt", idle_msvcrt):
            self.assertEqual(io_handler.poll_key(), (None, None))

    def test_poll_key_uppercase_wasd(self) -> None:
        wasd_msvcrt = SimpleNamespace(kbhit=lambda: True, getch=lambda: b"W")
        with patch("io_handler.msvcrt", wasd_msvcrt):
            self.assertEqual(io_handler.poll_key(), ("move", (0, -1)))

    def test_poll_key_right_arrow(self) -> None:
        arrow_seq = iter([b"\xe0", b"M"])
        arrow_msvcrt = SimpleNamespace(kbhit=lambda: True, getch=lambda: next(arrow_seq))
        with patch("io_handler.msvcrt", arrow_msvcrt):
            self.assertEqual(io_handler.poll_key(), ("move", (1, 0)))

    def test_poll_key_command(self) -> None:
        cmd_msvcrt = SimpleNamespace(kbhit=lambda: True, getch=lambda: b"F")
        with patch("io_handler.msvcrt", cmd_msvcrt):
            self.assertEqual(io_handler.poll_key(), ("f", None))


if __name__ == "__main__":
    unittest.main()
