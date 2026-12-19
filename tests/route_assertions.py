"""Общие проверки результата поиска пути на эталонной карте."""

import maps


class RouteAssertions:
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
