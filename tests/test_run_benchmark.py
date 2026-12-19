"""Тесты функции benchmark.run_benchmark()."""

import io
import unittest
from unittest.mock import patch

import benchmark


class TestRunBenchmark(unittest.TestCase):
    def show_table(self, wait):
        path = [(1, 1), (2, 1), (3, 1)]
        stats = {
            "A*": (path, set(path), 0.12),
            "Dijkstra": (path, set(path), 0.25),
            "BFS": (path, set(path) | {(1, 2), (2, 2), (3, 2)}, 0.30),
        }
        results = {1: (path[0], path[-1], stats)}
        buf = io.StringIO()
        with patch("benchmark.clear_screen") as clear, patch(
            "benchmark.collect_benchmark_stats", return_value=results
        ), patch("sys.stdout", buf), patch("builtins.input") as prompt:
            benchmark.run_benchmark(wait_for_enter=wait)
        return buf.getvalue(), clear, prompt

    def test_run_benchmark_node_reduction(self) -> None:
        output, _, _ = self.show_table(wait=False)
        self.assertIn("+50.0%", output)

    def test_run_benchmark_table_header(self) -> None:
        output, clear, _ = self.show_table(wait=False)
        clear.assert_called_once()
        self.assertIn("СРАВНЕНИЕ АЛГОРИТМОВ ПОИСКА ПУТИ", output)

    def test_run_benchmark_without_prompt(self) -> None:
        _, _, prompt = self.show_table(wait=False)
        prompt.assert_not_called()

    def test_run_benchmark_wait_for_enter(self) -> None:
        _, _, prompt = self.show_table(wait=True)
        prompt.assert_called_once()


if __name__ == "__main__":
    unittest.main()
