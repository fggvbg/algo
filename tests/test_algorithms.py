"""Тесты алгоритмического ядра поиска пути (algorithms.py)."""

import unittest

import algorithms
import maps


class TestAlgorithms(unittest.TestCase):
    def test_reconstruct(self) -> None:
        parent = {(1, 0): (0, 0), (2, 0): (1, 0), (2, 1): (2, 0)}
        self.assertEqual(algorithms.reconstruct(parent, (2, 1)), [(0, 0), (1, 0), (2, 0), (2, 1)])
        self.assertEqual(algorithms.reconstruct({}, (0, 0)), [(0, 0)])

    def test_astar_reference_maps_and_edge_cases(self) -> None:
        expected_lengths = {1: 48, 2: 22, 4: 64}
        for map_id, exp_len in expected_lengths.items():
            grid, start, goal = maps.build_map(map_id)
            path, visited, ms = algorithms.astar(grid, start, goal)
            self.assertIsNotNone(path)
            self.assertEqual(path[0], start)
            self.assertEqual(path[-1], goal)
            self.assertEqual(len(path) - 1, exp_len)
            self.assertIn(start, visited)
            self.assertGreaterEqual(ms, 0.0)

        grid3, s3, g3 = maps.build_map(3)
        path3, visited3, _ = algorithms.astar(grid3, s3, g3)
        self.assertIsNone(path3)
        self.assertGreater(len(visited3), 0)

        same_path, same_visited, _ = algorithms.astar(grid3, s3, s3)
        self.assertEqual(same_path, [s3])
        self.assertEqual(same_visited, {s3})

        blocked_path, blocked_visited, _ = algorithms.astar(grid3, (0, 0), g3)
        self.assertIsNone(blocked_path)
        self.assertEqual(blocked_visited, set())

    def test_dijkstra_reference_maps_and_edge_cases(self) -> None:
        expected_lengths = {1: 48, 2: 22, 4: 64}
        for map_id, exp_len in expected_lengths.items():
            grid, start, goal = maps.build_map(map_id)
            path, visited, ms = algorithms.dijkstra(grid, start, goal)
            self.assertIsNotNone(path)
            self.assertEqual(len(path) - 1, exp_len)
            self.assertIn(goal, visited)
            self.assertGreaterEqual(ms, 0.0)

        grid3, s3, g3 = maps.build_map(3)
        path3, _, _ = algorithms.dijkstra(grid3, s3, g3)
        self.assertIsNone(path3)

        bad_path, bad_visited, _ = algorithms.dijkstra(grid3, s3, (0, 0))
        self.assertIsNone(bad_path)
        self.assertEqual(bad_visited, set())

    def test_bfs_reference_maps_and_edge_cases(self) -> None:
        expected_lengths = {1: 48, 2: 22, 4: 64}
        for map_id, exp_len in expected_lengths.items():
            grid, start, goal = maps.build_map(map_id)
            path, visited, ms = algorithms.bfs(grid, start, goal)
            self.assertIsNotNone(path)
            self.assertEqual(len(path) - 1, exp_len)
            self.assertIn(goal, visited)
            self.assertGreaterEqual(ms, 0.0)

        grid3, s3, g3 = maps.build_map(3)
        path3, _, _ = algorithms.bfs(grid3, s3, g3)
        self.assertIsNone(path3)

        bad_path, bad_visited, _ = algorithms.bfs(grid3, (0, 0), g3)
        self.assertIsNone(bad_path)
        self.assertEqual(bad_visited, set())


if __name__ == "__main__":
    unittest.main()
