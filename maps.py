"""Генерация детерминированных тестовых карт и проверки проходимости сетки.

Модуль определяет 2D-представление сетки ``grid[y][x]`` (``0`` — свободная
клетка, ``1`` — стена), координатную систему ``(x, y)`` и базовые операции
проверки проходимости и 4-связной смежности.
"""

import random


def build_map(map_id: int):
    """Создаёт эталонную 2D-карту по идентификатору.

    Доступные карты:
        * ``1`` — лабиринт 17x17 (Recursive Backtracker, ``seed=42`` + 2 петли);
        * ``2`` — открытое поле 15x15 с U-образной ловушкой;
        * ``3`` — поле 15x15 с полностью замурованным финишем (пути нет);
        * ``4`` — большое поле 35x35 (25% случайных стен, ``seed=2026`` + змеевидный коридор).

    Args:
        map_id (int): Идентификатор карты в диапазоне ``1..4``.

    Returns:
        tuple[list[list[int]], tuple[int, int], tuple[int, int]]: Кортеж
            ``(grid, start, goal)``, где ``grid`` — матрица высотой ``H`` и
            шириной ``W`` со значениями ``0`` (проходимо) и ``1`` (стена),
            ``start`` и ``goal`` — координаты ``(x, y)``.

    Raises:
        ValueError: Если ``map_id`` является ``bool`` или не входит в ``(1, 2, 3, 4)``.
    """
    if isinstance(map_id, bool) or map_id not in (1, 2, 3, 4):
        raise ValueError(f"Неизвестный идентификатор карты: {map_id}")
    if map_id == 1:
        size = 17
        grid = [[1] * size for _ in range(size)]
        rng = random.Random(42)
        start = (1, 1)
        grid[start[1]][start[0]] = 0
        visited = {start}
        stack = [start]

        while stack:
            x, y = stack[-1]
            options = [
                (x + dx, y + dy)
                for dx, dy in ((0, -2), (2, 0), (0, 2), (-2, 0))
                if 1 <= x + dx < size - 1
                and 1 <= y + dy < size - 1
                and (x + dx, y + dy) not in visited
            ]
            if not options:
                stack.pop()
                continue
            nx, ny = rng.choice(options)
            grid[(y + ny) // 2][(x + nx) // 2] = 0
            grid[ny][nx] = 0
            visited.add((nx, ny))
            stack.append((nx, ny))

        # Добавляем пару петель для альтернативных обходных маршрутов
        grid[5][6] = 0
        grid[11][10] = 0
        return grid, (1, 1), (15, 15)

    if map_id == 2:
        size = 15
        grid = [
            [1 if x in (0, size - 1) or y in (0, size - 1) else 0 for x in range(size)]
            for y in range(size)
        ]
        for y in range(3, 12):
            grid[y][5] = 1
            grid[y][9] = 1
        for x in range(5, 10):
            grid[11][x] = 1
        return grid, (7, 13), (7, 7)

    if map_id == 3:
        size = 15
        grid = [
            [1 if x in (0, size - 1) or y in (0, size - 1) else 0 for x in range(size)]
            for y in range(size)
        ]
        for wx, wy in ((11, 7), (13, 7), (12, 6), (12, 8)):
            grid[wy][wx] = 1
        return grid, (2, 7), (12, 7)

    size = 35
    grid = [
        [1 if x in (0, size - 1) or y in (0, size - 1) else 0 for x in range(size)]
        for y in range(size)
    ]
    rng = random.Random(2026)
    for y in range(1, size - 1):
        for x in range(1, size - 1):
            if rng.random() < 0.25:
                grid[y][x] = 1

    # Прорезаем гарантированный змеевидный коридор через центр поля
    waypoints = [
        (1, 1), (1, 7), (33, 7), (33, 14),
        (2, 14), (2, 21), (32, 21), (32, 28),
        (1, 28), (1, 33), (33, 33),
    ]
    for i in range(len(waypoints) - 1):
        x1, y1 = waypoints[i]
        x2, y2 = waypoints[i + 1]
        dx = 0 if x1 == x2 else (1 if x2 > x1 else -1)
        dy = 0 if y1 == y2 else (1 if y2 > y1 else -1)
        cx, cy = x1, y1
        while True:
            grid[cy][cx] = 0
            if (cx, cy) == (x2, y2):
                break
            cx += dx
            cy += dy

    return grid, (1, 1), (33, 33)


def is_walkable(grid, x: int, y: int) -> bool:
    """Проверяет, находится ли клетка в пределах сетки и свободна ли она.

    Args:
        grid (list[list[int]]): Двумерная матрица сетки ``grid[y][x]``.
        x (int): Горизонтальная координата (столбец).
        y (int): Вертикальная координата (строка).

    Returns:
        bool: ``True``, если ``0 <= y < len(grid)``, ``0 <= x < len(grid[0])``
            и ``grid[y][x] == 0``; иначе ``False``.
    """
    return 0 <= y < len(grid) and 0 <= x < len(grid[0]) and grid[y][x] == 0


def get_neighbors(grid, pos):
    """Генерирует 4-связных проходимых соседей для указанной клетки.

    Порядок обхода соседей: вправо, влево, вниз, вверх.

    Args:
        grid (list[list[int]]): Двумерная матрица сетки ``grid[y][x]``.
        pos (tuple[int, int]): Текущая координата ``(x, y)``.

    Yields:
        tuple[int, int]: Координаты ``(nx, ny)`` каждого проходимого соседа.
    """
    x, y = pos
    for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
        if is_walkable(grid, nx, ny):
            yield nx, ny
