"""Тесты функции maps.build_map()."""

import unittest

import maps


class TestBuildMap(unittest.TestCase):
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


if __name__ == "__main__":
    unittest.main()
