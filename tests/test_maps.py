"""Тесты генерации карт и проверок проходимости (maps.py)."""

import unittest

import maps


class TestMaps(unittest.TestCase):
    def test_build_map_valid_maps_and_determinism(self) -> None:
        expected_dims = {
            1: (17, 17, (1, 1), (15, 15)),
            2: (15, 15, (7, 13), (7, 7)),
            3: (15, 15, (2, 7), (12, 7)),
            4: (35, 35, (1, 1), (33, 33)),
        }
        for map_id, (w, h, exp_start, exp_goal) in expected_dims.items():
            grid1, start1, goal1 = maps.build_map(map_id)
            grid2, start2, goal2 = maps.build_map(map_id)
            self.assertEqual(len(grid1), h)
            self.assertEqual(len(grid1[0]), w)
            self.assertEqual(start1, exp_start)
            self.assertEqual(goal1, exp_goal)
            self.assertEqual(grid1, grid2)
            self.assertEqual(start1, start2)
            self.assertEqual(goal1, goal2)
            self.assertTrue(maps.is_walkable(grid1, *start1))
            self.assertTrue(maps.is_walkable(grid1, *goal1))

    def test_build_map_invalid_map_id_raises_value_error(self) -> None:
        for invalid in (0, 5, -1, True):
            with self.assertRaises(ValueError):
                maps.build_map(invalid)

    def test_is_walkable(self) -> None:
        grid = [
            [1, 1, 1],
            [1, 0, 1],
            [1, 1, 1],
        ]
        self.assertTrue(maps.is_walkable(grid, 1, 1))
        self.assertFalse(maps.is_walkable(grid, 0, 0))
        self.assertFalse(maps.is_walkable(grid, -1, 1))
        self.assertFalse(maps.is_walkable(grid, 3, 1))
        self.assertFalse(maps.is_walkable(grid, 1, 3))

    def test_get_neighbors(self) -> None:
        grid = [
            [1, 0, 1],
            [0, 0, 1],
            [1, 0, 0],
        ]
        neighbors = list(maps.get_neighbors(grid, (1, 1)))
        self.assertEqual(set(neighbors), {(0, 1), (1, 0), (1, 2)})


if __name__ == "__main__":
    unittest.main()
