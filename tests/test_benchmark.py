"""Тесты подсистемы бенчмаркинга (benchmark.py)."""

import io
import unittest
from unittest.mock import patch

import benchmark


class TestBenchmark(unittest.TestCase):
    def test_collect_benchmark_stats(self) -> None:
        results = benchmark.collect_benchmark_stats()
        self.assertEqual(set(results.keys()), {1, 2, 3, 4})

        for map_id in (1, 2, 3, 4):
            start, goal, stats = results[map_id]
            self.assertIsInstance(start, tuple)
            self.assertIsInstance(goal, tuple)
            self.assertEqual(set(stats.keys()), {"A*", "Dijkstra", "BFS"})

        # NFR-002 / NFR-003: на карте 4 длина 64, сокращение узлов A* относительно BFS >= 80%
        _, _, stats4 = results[4]
        astar_path, astar_visited, astar_ms = stats4["A*"]
        bfs_path, bfs_visited, _ = stats4["BFS"]
        self.assertEqual(len(astar_path) - 1, 64)
        self.assertEqual(len(bfs_path) - 1, 64)
        reduction = (len(bfs_visited) - len(astar_visited)) / len(bfs_visited) * 100.0
        self.assertGreaterEqual(reduction, 80.0)
        self.assertGreaterEqual(astar_ms, 0.0)

    def test_run_benchmark(self) -> None:
        fake_stats = {
            1: (
                (1, 1),
                (3, 3),
                {
                    "A*": ([(1, 1), (2, 1), (3, 1)], {(1, 1), (2, 1)}, 0.12),
                    "Dijkstra": ([(1, 1), (2, 1), (3, 1)], {(1, 1), (2, 1), (2, 2)}, 0.25),
                    "BFS": ([(1, 1), (2, 1), (3, 1)], {(1, 1), (2, 1), (2, 2), (1, 2)}, 0.30),
                },
            )
        }
        buf = io.StringIO()
        with patch("benchmark.clear_screen") as mock_clear, patch(
            "benchmark.collect_benchmark_stats", return_value=fake_stats
        ), patch("sys.stdout", buf), patch("builtins.input") as mock_input:
            benchmark.run_benchmark(wait_for_enter=False)
            mock_clear.assert_called_once()
            mock_input.assert_not_called()

        output = buf.getvalue()
        self.assertIn("СРАВНЕНИЕ АЛГОРИТМОВ ПОИСКА ПУТИ", output)
        self.assertIn("+50.0%", output)

        with patch("benchmark.clear_screen"), patch(
            "benchmark.collect_benchmark_stats", return_value=fake_stats
        ), patch("sys.stdout", io.StringIO()), patch("builtins.input") as mock_input:
            benchmark.run_benchmark(wait_for_enter=True)
            mock_input.assert_called_once()


if __name__ == "__main__":
    unittest.main()
