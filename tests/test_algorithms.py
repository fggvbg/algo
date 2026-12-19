"""Тесты алгоритмического ядра поиска пути (algorithms.py)."""

import unittest

import algorithms
import maps


class TestAlgorithms(unittest.TestCase):
    def test_reconstruct_parent_chain(self) -> None:
        parent = {(1, 0): (0, 0), (2, 0): (1, 0), (2, 1): (2, 0)}
        path = algorithms.reconstruct(parent, (2, 1))
        self.assertEqual(path, [(0, 0), (1, 0), (2, 0), (2, 1)])

    def test_reconstruct_single_node(self) -> None:
        self.assertEqual(algorithms.reconstruct({}, (0, 0)), [(0, 0)])

    def assert_route(self, search, map_id, length):
        grid, start, goal = maps.build_map(map_id)
        path, visited, ms = search(grid, start, goal)
        self.assertIsNotNone(path)
        self.assertEqual((path[0], path[-1]), (start, goal))
        self.assertEqual(len(path) - 1, length)
        self.assertTrue({start, goal} <= visited)
        self.assertGreaterEqual(ms, 0.0)
        for (x, y), (nx, ny) in zip(path, path[1:]):
            self.assertEqual(abs(nx - x) + abs(ny - y), 1)
            self.assertEqual(grid[ny][nx], 0)

    def test_astar_map_1_shortest_path(self) -> None:
        self.assert_route(algorithms.astar, 1, 48)

    def test_astar_map_2_shortest_path(self) -> None:
        self.assert_route(algorithms.astar, 2, 22)

    def test_astar_map_4_shortest_path(self) -> None:
        self.assert_route(algorithms.astar, 4, 64)

    def test_astar_map_3_unreachable(self) -> None:
        grid, start, goal = maps.build_map(3)
        path, visited, _ = algorithms.astar(grid, start, goal)
        self.assertIsNone(path)
        self.assertIn(start, visited)

    def test_astar_same_start_goal(self) -> None:
        path, visited, _ = algorithms.astar([[0]], (0, 0), (0, 0))
        self.assertEqual(path, [(0, 0)])
        self.assertEqual(visited, {(0, 0)})

    def test_astar_blocked_start(self) -> None:
        path, visited, _ = algorithms.astar([[1, 0]], (0, 0), (1, 0))
        self.assertIsNone(path)
        self.assertEqual(visited, set())

    def test_astar_blocked_goal(self) -> None:
        path, visited, _ = algorithms.astar([[0, 1]], (0, 0), (1, 0))
        self.assertIsNone(path)
        self.assertEqual(visited, set())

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
