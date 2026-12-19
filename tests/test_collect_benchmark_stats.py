"""Тесты функции benchmark.collect_benchmark_stats()."""

import unittest
from unittest.mock import patch

import benchmark


class TestCollectBenchmarkStats(unittest.TestCase):
    def test_collect_benchmark_stats_all_maps(self) -> None:
        with patch("benchmark.BENCHMARK_REPEATS_MAP4", 1):
            results = benchmark.collect_benchmark_stats()
        self.assertEqual(set(results), {1, 2, 3, 4})

    def assert_map_stats(self, map_id, expected_start, expected_goal):
        with patch("benchmark.BENCHMARK_REPEATS_MAP4", 1):
            start, goal, stats = benchmark.collect_benchmark_stats()[map_id]
        self.assertEqual((start, goal), (expected_start, expected_goal))
        self.assertEqual(set(stats), {"A*", "Dijkstra", "BFS"})

    def test_collect_benchmark_stats_map1_entries(self) -> None:
        self.assert_map_stats(1, (1, 1), (15, 15))

    def test_collect_benchmark_stats_map2_entries(self) -> None:
        self.assert_map_stats(2, (7, 13), (7, 7))

    def test_collect_benchmark_stats_map3_entries(self) -> None:
        self.assert_map_stats(3, (2, 7), (12, 7))

    def test_collect_benchmark_stats_map4_entries(self) -> None:
        self.assert_map_stats(4, (1, 1), (33, 33))

    def test_collect_benchmark_stats_map4_average(self) -> None:
        samples = [(None, set(), ms) for ms in (0, 0, 0, 2, 6)]
        with patch("benchmark.BENCHMARK_REPEATS_MAP4", 2), patch(
            "benchmark.astar", side_effect=samples
        ):
            results = benchmark.collect_benchmark_stats()
        self.assertEqual(results[4][2]["A*"][2], 4.0)

    def test_collect_benchmark_stats_map4_path_length(self) -> None:
        with patch("benchmark.BENCHMARK_REPEATS_MAP4", 1):
            stats = benchmark.collect_benchmark_stats()[4][2]
        self.assertEqual(len(stats["A*"][0]) - 1, 64)
        self.assertEqual(len(stats["BFS"][0]) - 1, 64)

    def test_collect_benchmark_stats_map4_node_reduction(self) -> None:
        with patch("benchmark.BENCHMARK_REPEATS_MAP4", 1):
            stats = benchmark.collect_benchmark_stats()[4][2]
        reduction = 1 - len(stats["A*"][1]) / len(stats["BFS"][1])
        self.assertGreaterEqual(reduction, 0.80)


if __name__ == "__main__":
    unittest.main()
