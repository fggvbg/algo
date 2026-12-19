"""Тесты функции main.parse_args()."""

import unittest
from unittest.mock import patch

import main


class TestParseArgs(unittest.TestCase):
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


if __name__ == "__main__":
    unittest.main()
