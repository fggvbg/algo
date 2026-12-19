"""Тесты функции io_handler.render_frame()."""

import io
import unittest
from unittest.mock import patch

import io_handler


class TestRenderFrame(unittest.TestCase):
    def test_render_frame_active_path(self) -> None:
        grid = [
            [1, 1, 1, 1],
            [1, 0, 0, 1],
            [1, 0, 0, 1],
            [1, 1, 1, 1],
        ]
        buf = io.StringIO()
        with patch("io_handler.sys.stdout", buf):
            io_handler.render_frame(
                grid=grid,
                cow=(1, 1),
                wolf=(2, 2),
                path=[(2, 2), (2, 1), (1, 1)],
                visited={(2, 2), (2, 1), (1, 2)},
                map_id=1,
                status="Тест кадра",
            )
        rendered = buf.getvalue()
        self.assertTrue(rendered.startswith("\033[H"))
        self.assertIn("Карта 1/4", rendered)
        self.assertIn("Тест кадра", rendered)
        self.assertIn("P * #", rendered)
        self.assertIn("o M #", rendered)

    def test_render_frame_collision(self) -> None:
        grid = [[0, 0], [0, 0]]
        overlap_buf = io.StringIO()
        with patch("io_handler.sys.stdout", overlap_buf):
            io_handler.render_frame(grid, (1, 1), (1, 1), None, set(), 2, "Поймана")
        self.assertIn("X", overlap_buf.getvalue())


if __name__ == "__main__":
    unittest.main()
