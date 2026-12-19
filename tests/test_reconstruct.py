"""Тесты функции algorithms.reconstruct()."""

import unittest

import algorithms


class TestReconstruct(unittest.TestCase):
    def test_reconstruct_parent_chain(self) -> None:
        parent = {(1, 0): (0, 0), (2, 0): (1, 0), (2, 1): (2, 0)}
        path = algorithms.reconstruct(parent, (2, 1))
        self.assertEqual(path, [(0, 0), (1, 0), (2, 0), (2, 1)])

    def test_reconstruct_single_node(self) -> None:
        self.assertEqual(algorithms.reconstruct({}, (0, 0)), [(0, 0)])


if __name__ == "__main__":
    unittest.main()
