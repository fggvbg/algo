"""Тесты функции maps.is_walkable()."""

import unittest

import maps


class TestIsWalkable(unittest.TestCase):
    def test_is_walkable_open(self) -> None:
        self.assertTrue(maps.is_walkable([[0]], 0, 0))

    def test_is_walkable_wall(self) -> None:
        self.assertFalse(maps.is_walkable([[0, 1]], 1, 0))

    def test_is_walkable_left_edge_outside(self) -> None:
        self.assertFalse(maps.is_walkable([[0]], -1, 0))

    def test_is_walkable_right_edge_outside(self) -> None:
        self.assertFalse(maps.is_walkable([[0]], 1, 0))

    def test_is_walkable_above_grid(self) -> None:
        self.assertFalse(maps.is_walkable([[0]], 0, -1))

    def test_is_walkable_below_grid(self) -> None:
        self.assertFalse(maps.is_walkable([[0]], 0, 1))


if __name__ == "__main__":
    unittest.main()
