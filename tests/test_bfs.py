"""Тесты функции algorithms.bfs()."""

import unittest

import algorithms
import maps
from tests.route_assertions import RouteAssertions


class TestBfs(RouteAssertions, unittest.TestCase):
    def test_bfs_map_1_shortest_path(self) -> None:
        self.assert_route(algorithms.bfs, 1, 48)

    def test_bfs_map_2_shortest_path(self) -> None:
        self.assert_route(algorithms.bfs, 2, 22)

    def test_bfs_map_4_shortest_path(self) -> None:
        self.assert_route(algorithms.bfs, 4, 64)

    def test_bfs_map_3_unreachable(self) -> None:
        grid, start, goal = maps.build_map(3)
        path, visited, _ = algorithms.bfs(grid, start, goal)
        self.assertIsNone(path)
        self.assertIn(start, visited)

    def test_bfs_excludes_pending_neighbors(self) -> None:
        # Из старта доступны два соседа. Правый (цель) извлекается первым.
        grid = [[0, 0], [0, 0]]
        path, visited, _ = algorithms.bfs(grid, (0, 0), (1, 0))
        self.assertEqual(path, [(0, 0), (1, 0)])
        self.assertEqual(visited, {(0, 0), (1, 0)})

    def test_bfs_same_start_goal(self) -> None:
        path, visited, _ = algorithms.bfs([[0]], (0, 0), (0, 0))
        self.assertEqual(path, [(0, 0)])
        self.assertEqual(visited, {(0, 0)})

    def test_bfs_blocked_start(self) -> None:
        path, visited, _ = algorithms.bfs([[1, 0]], (0, 0), (1, 0))
        self.assertIsNone(path)
        self.assertEqual(visited, set())

    def test_bfs_blocked_goal(self) -> None:
        path, visited, _ = algorithms.bfs([[0, 1]], (0, 0), (1, 0))
        self.assertIsNone(path)
        self.assertEqual(visited, set())


if __name__ == "__main__":
    unittest.main()
