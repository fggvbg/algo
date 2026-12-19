"""Тесты интерактивного игрового цикла (game.py) с моками ввода-вывода и таймера."""

import unittest
from unittest.mock import patch

import game


def _small_map():
    # 5x5 открытое поле со стенами по периметру: корова (1,1), волк (3,3)
    grid = [
        [1, 1, 1, 1, 1],
        [1, 0, 0, 0, 1],
        [1, 0, 0, 0, 1],
        [1, 0, 0, 0, 1],
        [1, 1, 1, 1, 1],
    ]
    return grid, (1, 1), (3, 3)


class TestPlayGame(unittest.TestCase):
    def mock_game(self, name, **kwargs):
        patcher = patch.object(game, name, **kwargs)
        self.addCleanup(patcher.stop)
        return patcher.start()

    def setUp(self):
        self.grid, self.cow, self.wolf = _small_map()
        self.clock = self.mock_game("time")
        self.clock.perf_counter.return_value = 0.0
        self.render = self.mock_game("render_frame")
        self.clear = self.mock_game("clear_screen")
        self.beep = self.mock_game("play_beep")
        self.benchmark = self.mock_game("run_benchmark")
        self.search = self.mock_game("astar", wraps=game.astar)

    def play(self, *commands):
        keys = [*commands, ("q", None)]
        with patch("game.build_map", side_effect=self.build_map), patch(
            "game.poll_key", side_effect=keys
        ):
            game.play_game()
        return self.render.call_args.args

    def build_map(self, map_id):
        return [row[:] for row in self.grid], self.cow, self.wolf

    def test_play_game_move_right(self) -> None:
        frame = self.play(("move", (1, 0)))
        self.assertEqual(frame[1], (2, 1))

    def test_play_game_move_into_wall(self) -> None:
        frame = self.play(("move", (-1, 0)))
        self.assertEqual(frame[1], self.cow)
        self.assertIn("Там стена", frame[6])

    def test_play_game_place_wall(self) -> None:
        frame = self.play(("f", None))
        self.assertEqual(frame[0][1][2], 1)

    def test_play_game_remove_wall(self) -> None:
        self.grid[1][2] = 1
        frame = self.play(("f", None))
        self.assertEqual(frame[0][1][2], 0)

    def test_play_game_protect_border(self) -> None:
        frame = self.play(("move", (-1, 0)), ("f", None))
        self.assertEqual(frame[0][1][0], 1)

    def test_play_game_protect_wolf_cell(self) -> None:
        self.wolf = (2, 1)
        frame = self.play(("f", None))
        self.assertEqual(frame[0][1][2], 0)

    def test_play_game_open_benchmark(self) -> None:
        self.play(("b", None))
        self.benchmark.assert_called_once_with()

    def test_play_game_restart_resets_direction(self) -> None:
        frame = self.play(("move", (0, 1)), ("r", None), ("f", None))
        self.assertEqual(frame[0][1][2], 1)
        self.assertEqual(frame[0][2][1], 0)

    def test_play_game_select_map(self) -> None:
        frame = self.play(("2", None))
        self.assertEqual(frame[5], 2)

    def test_play_game_quit(self) -> None:
        self.play()
        self.render.assert_called_once()
        self.assertEqual(self.clear.call_count, 2)

    def test_play_game_collision_stops_search(self) -> None:
        self.wolf = (2, 1)
        self.play(("move", (1, 0)), (None, None))
        self.search.assert_called_once()
        self.beep.assert_called_once()

    def test_play_game_wolf_waits_before_deadline(self) -> None:
        frame = self.play()
        self.assertEqual(frame[2], self.wolf)

    def test_play_game_wolf_catches_cow_on_timer(self) -> None:
        self.wolf = (2, 1)
        self.clock.perf_counter.side_effect = [0.0, game.WOLF_INTERVAL_SEC]
        frame = self.play()
        self.assertEqual(frame[2], self.cow)
        self.assertIn("Волк догнал", frame[6])
        self.beep.assert_called_once()

    def test_play_game_no_path_on_timer(self) -> None:
        self.grid[1][2] = self.grid[2][1] = 1
        self.clock.perf_counter.side_effect = [0.0, game.WOLF_INTERVAL_SEC]
        frame = self.play()
        self.assertIn("замурован", frame[6])


if __name__ == "__main__":
    unittest.main()
