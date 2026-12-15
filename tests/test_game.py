"""Тесты интерактивного игрового цикла (game.py) с моками ввода-вывода и таймера."""

import unittest
from unittest.mock import patch

import game


def _small_map(_map_id: int):
    # 5x5 открытое поле со стенами по периметру: корова (1,1), волк (3,3)
    grid = [
        [1, 1, 1, 1, 1],
        [1, 0, 0, 0, 1],
        [1, 0, 0, 0, 1],
        [1, 0, 0, 0, 1],
        [1, 1, 1, 1, 1],
    ]
    return grid, (1, 1), (3, 3)


class TestGame(unittest.TestCase):
    def test_play_game_movement_walls_benchmark_restart_and_quit(self) -> None:
        # 1) Шаг вправо ('d'), стена вперед ('f'), бенчмарк ('b'),
        #    шаг вниз ('s') -> last_dir=(0,1), рестарт ('r') -> last_dir сброшен в (1,0),
        #    проверка 'f' после рестарта ставит стену в (2,1), смена карты ('2'), выход ('q').
        keys = iter(
            [
                ("move", (1, 0)),
                ("f", None),
                ("b", None),
                ("move", (0, 1)),
                ("r", None),
                ("f", None),
                ("2", None),
                ("q", None),
            ]
        )
        frames = []

        def fake_render(grid, cow, wolf, path, visited, map_id, status):
            frames.append(([row[:] for row in grid], cow, wolf, map_id, status))

        with patch("game.build_map", side_effect=_small_map), patch(
            "game.poll_key", side_effect=lambda: next(keys, ("q", None))
        ), patch("game.render_frame", side_effect=fake_render), patch(
            "game.clear_screen"
        ) as mock_clear, patch("game.run_benchmark") as mock_bench, patch(
            "game.play_beep"
        ), patch("game.time.sleep"), patch(
            "game.time.perf_counter", return_value=0.0
        ):
            game.play_game()

        mock_bench.assert_called_once()
        self.assertGreaterEqual(mock_clear.call_count, 4)

        # После ('r') и сразу ('f') стена должна появиться в (cow[0]+1, cow[1]) = (2, 1), а не в (1, 2)
        grid_after_restart_wall = frames[6][0]
        self.assertEqual(grid_after_restart_wall[1][2], 1)
        self.assertEqual(grid_after_restart_wall[2][1], 0)
        self.assertEqual(frames[7][3], 2)

    def test_play_game_game_over_stops_astar_recalculation(self) -> None:
        # Корова делает шаг на клетку волка -> game_over=True, следующие 3 холостых тика не вызывают astar()
        def adjacent_map(_map_id: int):
            grid = [
                [1, 1, 1, 1, 1],
                [1, 0, 0, 0, 1],
                [1, 0, 0, 0, 1],
                [1, 0, 0, 0, 1],
                [1, 1, 1, 1, 1],
            ]
            return grid, (1, 1), (2, 1)

        keys = iter(
            [
                ("move", (1, 0)),  # корова набегает на волка (2,1) -> game_over
                (None, None),
                (None, None),
                ("q", None),
            ]
        )
        astar_calls = []

        def spy_astar(grid, start, goal):
            astar_calls.append((start, goal))
            return [start, goal], {start, goal}, 0.01

        with patch("game.build_map", side_effect=adjacent_map), patch(
            "game.astar", side_effect=spy_astar
        ), patch("game.poll_key", side_effect=lambda: next(keys, ("q", None))), patch(
            "game.render_frame"
        ), patch("game.clear_screen"), patch("game.play_beep") as mock_beep, patch(
            "game.time.sleep"
        ), patch("game.time.perf_counter", return_value=0.0):
            game.play_game()

        mock_beep.assert_called_once()
        # Первый кадр: astar вызывается; после наступления game_over на 2-м..4-м кадрах повторных вызовов нет
        self.assertEqual(len(astar_calls), 1)

    def test_play_game_wolf_catches_cow_on_timer_and_walled_wolf(self) -> None:
        # Проверяем ветку движения волка по таймеру и статус "Волк замурован"
        def walled_map(_map_id: int):
            grid = [
                [1, 1, 1, 1, 1],
                [1, 0, 1, 0, 1],
                [1, 1, 1, 0, 1],
                [1, 0, 0, 0, 1],
                [1, 1, 1, 1, 1],
            ]
            return grid, (1, 1), (3, 3)

        statuses = []
        keys = iter([(None, None), ("q", None)])
        times = iter([0.0, 10.0, 20.0, 30.0])

        with patch("game.build_map", side_effect=walled_map), patch(
            "game.poll_key", side_effect=lambda: next(keys, ("q", None))
        ), patch(
            "game.render_frame",
            side_effect=lambda _g, _c, _w, _p, _v, _m, st: statuses.append(st),
        ), patch("game.clear_screen"), patch("game.play_beep"), patch(
            "game.time.sleep"
        ), patch("game.time.perf_counter", side_effect=lambda: next(times, 30.0)):
            game.play_game()

        self.assertTrue(any("замурован" in st for st in statuses))


if __name__ == "__main__":
    unittest.main()
