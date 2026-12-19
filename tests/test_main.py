"""Тесты точки входа и CLI-аргументов (main.py)."""

import unittest
from types import SimpleNamespace
from unittest.mock import patch

import main


class TestMain(unittest.TestCase):
    def setUp(self):
        for patcher in (patch("main.keyboard_mode"), patch("main.sys.stdin.isatty", return_value=True)):
            self.addCleanup(patcher.stop)
            patcher.start()

    def test_parse_args_default(self) -> None:
        with patch("sys.argv", ["main.py"]):
            args = main.parse_args()
            self.assertFalse(args.benchmark_only)
            self.assertFalse(args.play_only)

    def test_parse_args_benchmark_only(self) -> None:
        with patch("sys.argv", ["main.py", "--benchmark-only"]):
            args = main.parse_args()
            self.assertTrue(args.benchmark_only)
            self.assertFalse(args.play_only)

    def test_parse_args_play_only(self) -> None:
        with patch("sys.argv", ["main.py", "--play-only"]):
            args = main.parse_args()
            self.assertFalse(args.benchmark_only)
            self.assertTrue(args.play_only)

    def test_main_benchmark_only(self) -> None:
        with patch("main.parse_args", return_value=SimpleNamespace(benchmark_only=True, play_only=False)), patch(
            "main.init_console"
        ) as mock_init, patch("main.run_benchmark") as mock_bench, patch("main.play_game") as mock_play:
            main.main()
            mock_init.assert_called_once()
            mock_bench.assert_called_once_with(wait_for_enter=False)
            mock_play.assert_not_called()

    def test_main_play_only(self) -> None:
        with patch("main.parse_args", return_value=SimpleNamespace(benchmark_only=False, play_only=True)), patch(
            "main.init_console"
        ) as mock_init, patch("main.run_benchmark") as mock_bench, patch("main.play_game") as mock_play:
            main.main()
            mock_init.assert_called_once()
            mock_bench.assert_not_called()
            mock_play.assert_called_once()

    def test_main_default(self) -> None:
        with patch("main.parse_args", return_value=SimpleNamespace(benchmark_only=False, play_only=False)), patch(
            "main.init_console"
        ) as mock_init, patch("main.run_benchmark") as mock_bench, patch("main.play_game") as mock_play:
            main.main()
            mock_init.assert_called_once()
            mock_bench.assert_called_once_with(wait_for_enter=True)
            mock_play.assert_called_once()


if __name__ == "__main__":
    unittest.main()
