"""Тесты функции maps.get_neighbors()."""

import unittest

import maps


class TestGetNeighbors(unittest.TestCase):
    def test_get_neighbors_excludes_walls(self) -> None:
        grid = [[1, 0, 1], [0, 0, 1], [1, 0, 0]]
        neighbors = maps.get_neighbors(grid, (1, 1))
        self.assertCountEqual(neighbors, [(0, 1), (1, 0), (1, 2)])

    def test_get_neighbors_corner(self) -> None:
        neighbors = maps.get_neighbors([[0, 0], [0, 0]], (0, 0))
        self.assertCountEqual(neighbors, [(1, 0), (0, 1)])


if __name__ == "__main__":
    unittest.main()
