"""Тесты функции algorithms.dijkstra()."""

import unittest

import algorithms
import maps
from tests.route_assertions import RouteAssertions


class TestDijkstra(RouteAssertions, unittest.TestCase):
    def test_dijkstra_map_1_shortest_path(self) -> None:
        self.assert_route(algorithms.dijkstra, 1, 48)

    def test_dijkstra_map_2_shortest_path(self) -> None:
        self.assert_route(algorithms.dijkstra, 2, 22)

    def test_dijkstra_map_4_shortest_path(self) -> None:
        self.assert_route(algorithms.dijkstra, 4, 64)

    def test_dijkstra_map_3_unreachable(self) -> None:
        grid, start, goal = maps.build_map(3)
        path, visited, _ = algorithms.dijkstra(grid, start, goal)
        self.assertIsNone(path)
        self.assertIn(start, visited)

    def test_dijkstra_same_start_goal(self) -> None:
        path, visited, _ = algorithms.dijkstra([[0]], (0, 0), (0, 0))
        self.assertEqual(path, [(0, 0)])
        self.assertEqual(visited, {(0, 0)})

    def test_dijkstra_blocked_start(self) -> None:
        path, visited, _ = algorithms.dijkstra([[1, 0]], (0, 0), (1, 0))
        self.assertIsNone(path)
        self.assertEqual(visited, set())

    def test_dijkstra_blocked_goal(self) -> None:
        path, visited, _ = algorithms.dijkstra([[0, 1]], (0, 0), (1, 0))
        self.assertIsNone(path)
        self.assertEqual(visited, set())


if __name__ == "__main__":
    unittest.main()
