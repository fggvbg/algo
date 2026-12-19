"""Тесты слоя консольного ввода-вывода (io_handler.py) с моками."""

import io
import unittest
from types import SimpleNamespace
from unittest.mock import MagicMock, patch

import io_handler


class TestIOHandler(unittest.TestCase):
    def test_init_console_enables_ansi(self) -> None:
        with patch("io_handler.os.name", "nt"), patch("io_handler.os.system") as system, patch(
            "io_handler.sys.stdout"
        ) as output, patch("io_handler.sys.stderr"):
            io_handler.init_console()
            system.assert_called_once_with("")
            output.reconfigure.assert_called_once_with(encoding="utf-8")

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

    def test_render_frame_active_path(self) -> None:
        grid = [
            [1, 1, 1, 1],
            [1, 0, 0, 1],
            [1, 0, 0, 1],
            [1, 1, 1, 1],
        ]
        buf = io.StringIO()
        with patch("io_handler.sys.stdout", buf):
            io_handler.render_frame(
                grid=grid,
                cow=(1, 1),
                wolf=(2, 2),
                path=[(2, 2), (2, 1), (1, 1)],
                visited={(2, 2), (2, 1), (1, 2)},
                map_id=1,
                status="Тест кадра",
            )
        rendered = buf.getvalue()
        self.assertTrue(rendered.startswith("\033[H"))
        self.assertIn("Карта 1/4", rendered)
        self.assertIn("Тест кадра", rendered)
        self.assertIn("P * #", rendered)
        self.assertIn("o M #", rendered)

    def test_render_frame_collision(self) -> None:
        grid = [[0, 0], [0, 0]]
        overlap_buf = io.StringIO()
        with patch("io_handler.sys.stdout", overlap_buf):
            io_handler.render_frame(grid, (1, 1), (1, 1), None, set(), 2, "Поймана")
        self.assertIn("X", overlap_buf.getvalue())


if __name__ == "__main__":
    unittest.main()
