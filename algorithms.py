"""Ядро алгоритмов поиска кратчайшего пути на 4-связной сетке: A*, Dijkstra, BFS.

Модуль полностью изолирован от консольного ввода-вывода и звука (зависит
только от ``maps.py`` и стандартной библиотеки). Все функции поиска
реализуют единый контракт возврата: ``(path, visited, elapsed_ms)``.
"""

import heapq
import time
from collections import deque

from maps import get_neighbors, is_walkable


def reconstruct(parent: dict, goal: tuple) -> list:
    """Восстанавливает кратчайший маршрут от старта до цели по словарю предков.

    Args:
        parent (dict[tuple[int, int], tuple[int, int]]): Словарь переходов
            вида ``{узел: предок}``, сформированный в процессе поиска.
        goal (tuple[int, int]): Целевая координата ``(x, y)``.

    Returns:
        list[tuple[int, int]]: Упорядоченный список координат от стартовой
            клетки до ``goal`` включительно. Если ``goal`` отсутствует в
            ``parent`` (например, ``start == goal``), возвращает ``[goal]``.
    """
    path = [goal]
    while path[-1] in parent:
        path.append(parent[path[-1]])
    path.reverse()
    return path


def astar(grid, start: tuple, goal: tuple):
    """Выполняет эвристический поиск кратчайшего пути алгоритмом A*.

    Использует двоичную кучу ``heapq``, допустимую манхэттенскую эвристику
    ``h = |x - goal_x| + |y - goal_y|`` и вторичный ключ приоритета
    ``h * 1.001`` для разрешения равенств (tie-breaking) в пользу узлов,
    ближайших к цели.

    Args:
        grid (list[list[int]]): Двумерная матрица сетки ``grid[y][x]``.
        start (tuple[int, int]): Стартовая позиция ``(x, y)``.
        goal (tuple[int, int]): Целевая позиция ``(x, y)``.

    Returns:
        tuple[list[tuple[int, int]] | None, set[tuple[int, int]], float]:
            Единый контракт ``(path, visited, elapsed_ms)``, где:
            ``path`` — список координат кратчайшего пути от ``start`` до
            ``goal`` или ``None``, если путь не найден / старт или цель
            непроходимы;
            ``visited`` — множество закрытых (обработанных) узлов;
            ``elapsed_ms`` — время выполнения поиска в миллисекундах.
    """
    t0 = time.perf_counter()
    if not is_walkable(grid, *start) or not is_walkable(grid, *goal):
        return None, set(), (time.perf_counter() - t0) * 1000.0

    counter = 0
    heap = [(0.0, 0.0, counter, start)]
    best_g = {start: 0}
    parent = {}
    visited = set()

    while heap:
        _, _, _, cur = heapq.heappop(heap)
        if cur in visited:
            continue
        visited.add(cur)

        if cur == goal:
            return reconstruct(parent, goal), visited, (time.perf_counter() - t0) * 1000.0

        for nxt in get_neighbors(grid, cur):
            new_g = best_g[cur] + 1
            if new_g < best_g.get(nxt, 10**9):
                best_g[nxt] = new_g
                parent[nxt] = cur
                h = abs(nxt[0] - goal[0]) + abs(nxt[1] - goal[1])
                counter += 1
                heapq.heappush(heap, (new_g + h, h * 1.001, counter, nxt))

    return None, visited, (time.perf_counter() - t0) * 1000.0


def dijkstra(grid, start: tuple, goal: tuple):
    """Выполняет поиск кратчайшего пути алгоритмом Дейкстры без эвристики.

    Использует двоичную кучу ``heapq`` с приоритетом по фактической стоимости
    маршрута ``g(n)`` и монотонным счётчиком для детерминированного порядка.

    Args:
        grid (list[list[int]]): Двумерная матрица сетки ``grid[y][x]``.
        start (tuple[int, int]): Стартовая позиция ``(x, y)``.
        goal (tuple[int, int]): Целевая позиция ``(x, y)``.

    Returns:
        tuple[list[tuple[int, int]] | None, set[tuple[int, int]], float]:
            Единый контракт ``(path, visited, elapsed_ms)``, где ``path`` —
            кратчайший путь или ``None`` при недостижимости цели, ``visited`` —
            множество обработанных узлов, ``elapsed_ms`` — время в мс.
    """
    t0 = time.perf_counter()
    if not is_walkable(grid, *start) or not is_walkable(grid, *goal):
        return None, set(), (time.perf_counter() - t0) * 1000.0

    counter = 0
    heap = [(0, counter, start)]
    best_g = {start: 0}
    parent = {}
    visited = set()

    while heap:
        dist, _, cur = heapq.heappop(heap)
        if cur in visited:
            continue
        visited.add(cur)

        if cur == goal:
            return reconstruct(parent, goal), visited, (time.perf_counter() - t0) * 1000.0

        for nxt in get_neighbors(grid, cur):
            new_g = dist + 1
            if new_g < best_g.get(nxt, 10**9):
                best_g[nxt] = new_g
                parent[nxt] = cur
                counter += 1
                heapq.heappush(heap, (new_g, counter, nxt))

    return None, visited, (time.perf_counter() - t0) * 1000.0


def bfs(grid, start: tuple, goal: tuple):
    """Выполняет послойный поиск кратчайшего пути в ширину (BFS).

    Использует двустороннюю очередь ``collections.deque`` на невзвешенной
    4-связной сетке. Клетки отмечаются при добавлении в очередь, чтобы избежать
    повторов. В результат входят только извлечённые клетки, включая цель.

    Args:
        grid (list[list[int]]): Двумерная матрица сетки ``grid[y][x]``.
        start (tuple[int, int]): Стартовая позиция ``(x, y)``.
        goal (tuple[int, int]): Целевая позиция ``(x, y)``.

    Returns:
        tuple[list[tuple[int, int]] | None, set[tuple[int, int]], float]:
            Единый контракт ``(path, visited, elapsed_ms)``, где ``path`` —
            кратчайший путь или ``None`` при недостижимости цели, ``visited`` —
            множество посещённых узлов, ``elapsed_ms`` — время в мс.
    """
    t0 = time.perf_counter()
    if not is_walkable(grid, *start) or not is_walkable(grid, *goal):
        return None, set(), (time.perf_counter() - t0) * 1000.0

    queue = deque([start])
    visited = {start}
    parent = {}

    while queue:
        cur = queue.popleft()
        if cur == goal:
            # Остаток очереди обнаружен, но ещё не обработан.
            visited.difference_update(queue)
            return reconstruct(parent, goal), visited, (time.perf_counter() - t0) * 1000.0

        for nxt in get_neighbors(grid, cur):
            if nxt not in visited:
                visited.add(nxt)
                parent[nxt] = cur
                queue.append(nxt)

    return None, visited, (time.perf_counter() - t0) * 1000.0
