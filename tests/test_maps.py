"""Тесты генерации карт и проверок проходимости (maps.py)."""

import unittest

import maps


class TestMaps(unittest.TestCase):
    def assert_layout(self, map_id, size, start, goal):
        grid, actual_start, actual_goal = maps.build_map(map_id)
        self.assertEqual(len(grid), size)
        self.assertEqual({len(row) for row in grid}, {size})
        self.assertEqual((actual_start, actual_goal), (start, goal))
        self.assertEqual(grid[start[1]][start[0]], 0)
        self.assertEqual(grid[goal[1]][goal[0]], 0)

    def test_build_map_1_layout(self) -> None:
        self.assert_layout(1, 17, (1, 1), (15, 15))

    def test_build_map_1_deterministic(self) -> None:
        self.assertEqual(maps.build_map(1), maps.build_map(1))

    def test_build_map_2_layout(self) -> None:
        self.assert_layout(2, 15, (7, 13), (7, 7))

    def test_build_map_2_deterministic(self) -> None:
        self.assertEqual(maps.build_map(2), maps.build_map(2))

    def test_build_map_3_layout(self) -> None:
        self.assert_layout(3, 15, (2, 7), (12, 7))

    def test_build_map_3_deterministic(self) -> None:
        self.assertEqual(maps.build_map(3), maps.build_map(3))

    def test_build_map_4_layout(self) -> None:
        self.assert_layout(4, 35, (1, 1), (33, 33))

    def test_build_map_4_deterministic(self) -> None:
        self.assertEqual(maps.build_map(4), maps.build_map(4))

    def test_build_map_rejects_zero(self) -> None:
        with self.assertRaises(ValueError):
            maps.build_map(0)

    def test_build_map_rejects_negative(self) -> None:
        with self.assertRaises(ValueError):
            maps.build_map(-1)

    def test_build_map_rejects_above_range(self) -> None:
        with self.assertRaises(ValueError):
            maps.build_map(5)

    def test_build_map_rejects_boolean(self) -> None:
        with self.assertRaises(ValueError):
            maps.build_map(True)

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

    def test_get_neighbors_excludes_walls(self) -> None:
        grid = [[1, 0, 1], [0, 0, 1], [1, 0, 0]]
        neighbors = maps.get_neighbors(grid, (1, 1))
        self.assertCountEqual(neighbors, [(0, 1), (1, 0), (1, 2)])

    def test_get_neighbors_corner(self) -> None:
        neighbors = maps.get_neighbors([[0, 0], [0, 0]], (0, 0))
        self.assertCountEqual(neighbors, [(1, 0), (0, 1)])


if __name__ == "__main__":
    unittest.main()
