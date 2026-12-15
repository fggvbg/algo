"""Интерактивный игровой цикл преследования в реальном времени с динамическими стенами.

Модуль реализует симуляцию «Корова (P) против Волка (M)», где автономный агент
преследует игрока по кратчайшему маршруту A* с шагом раз в ``WOLF_INTERVAL_SEC``,
а игрок может перемещаться и динамически устанавливать/ломать препятствия.
"""

import time

from algorithms import astar
from benchmark import run_benchmark
from config import FRAME_DELAY_SEC, WOLF_INTERVAL_SEC
from io_handler import clear_screen, play_beep, poll_key, render_frame
from maps import build_map, is_walkable


def play_game() -> None:
    """Запускает основной игровой цикл симуляции «Корова (P) vs Волк (M)».

    На каждой итерации цикла (период ``FRAME_DELAY_SEC``):
        * пока раунд не завершён (``not game_over``), пересчитывает маршрут
          ``astar(grid, wolf, cow)``;
        * по таймеру ``WOLF_INTERVAL_SEC`` перемещает Волка на ``path[1]``,
          обрабатывая поимку Коровы или полную изоляцию («Волк замурован»);
        * отрисовывает кадр через ``render_frame()``;
        * опрашивает клавиатуру через ``poll_key()``: движение (``WASD``/стрелки),
          переключение динамической стены (``F`` с защитой рамки и клетки Волка),
          выбор карты (``1..4``), вызов бенчмарка (``B``), рестарт (``R``) и
          выход (``Q``).

    Returns:
        None
    """
    map_id = 1
    grid, cow, wolf = build_map(map_id)
    last_dir = (1, 0)
    next_wolf_move = time.perf_counter() + WOLF_INTERVAL_SEC
    status = "Убегай от Волка! Он бежит в реальном времени по A*."
    game_over = False

    path, visited = None, set()

    clear_screen()

    while True:
        now = time.perf_counter()
        if not game_over:
            path, visited, _ = astar(grid, wolf, cow)

        # Движение волка в реальном времени по таймеру
        if not game_over and now >= next_wolf_move:
            next_wolf_move = now + WOLF_INTERVAL_SEC
            if path and len(path) > 1:
                wolf = path[1]
                if wolf == cow:
                    game_over = True
                    status = "ПОРАЖЕНИЕ! Волк догнал корову. Жми R для рестарта или Q для выхода."
                    play_beep()
            elif not path:
                status = "Путь не найден! Волк замурован."

        render_frame(grid, cow, wolf, path, visited, map_id, status)

        cmd, direction = poll_key()
        if cmd is not None:
            if cmd == "q":
                clear_screen()
                break
            if cmd == "b":
                run_benchmark()
                clear_screen()
                next_wolf_move = time.perf_counter() + WOLF_INTERVAL_SEC
                continue
            if cmd in ("1", "2", "3", "4"):
                map_id = int(cmd)
                grid, cow, wolf = build_map(map_id)
                last_dir = (1, 0)
                game_over = False
                next_wolf_move = time.perf_counter() + WOLF_INTERVAL_SEC
                status = f"Загружена карта {map_id}."
                clear_screen()
                continue
            if cmd == "r":
                grid, cow, wolf = build_map(map_id)
                last_dir = (1, 0)
                game_over = False
                next_wolf_move = time.perf_counter() + WOLF_INTERVAL_SEC
                status = "Раунд перезапущен!"
                clear_screen()
                continue

            if not game_over:
                if cmd == "f":
                    tx, ty = cow[0] + last_dir[0], cow[1] + last_dir[1]
                    if 0 < tx < len(grid[0]) - 1 and 0 < ty < len(grid) - 1 and (tx, ty) != wolf:
                        grid[ty][tx] = 0 if grid[ty][tx] == 1 else 1
                        status = (
                            "Поставлена стена! Маршрут A* перестроен."
                            if grid[ty][tx] == 1
                            else "Стена сломана!"
                        )
                    else:
                        status = "Нельзя менять внешнюю границу или клетку с волком."
                elif cmd == "move" and direction is not None:
                    dx, dy = direction
                    last_dir = (dx, dy)
                    nx, ny = cow[0] + dx, cow[1] + dy
                    if is_walkable(grid, nx, ny):
                        cow = (nx, ny)
                        if cow == wolf:
                            game_over = True
                            status = "ПОРАЖЕНИЕ! Ты набежал на волка. Жми R!"
                            play_beep()
                    else:
                        status = "Там стена!"

        time.sleep(FRAME_DELAY_SEC)
