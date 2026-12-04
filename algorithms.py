"""Ядро алгоритмов поиска кратчайшего пути на 4-связной сетке: A*, Dijkstra, BFS."""

import heapq
import time
from collections import deque

from maps import get_neighbors, is_walkable


def reconstruct(parent: dict, goal: tuple) -> list:
    """Восстанавливает кратчайший маршрут от старта до цели по словарю предков."""
    path = [goal]
    while path[-1] in parent:
        path.append(parent[path[-1]])
    path.reverse()
    return path


def astar(grid, start: tuple, goal: tuple):
    """Эвристический поиск A* с манхэттенским расстоянием и tie-breaking по h."""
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
    """Классический алгоритм Дейкстры на двоичной куче (без эвристики)."""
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
    """Поиск в ширину (Breadth-First Search) на базе очереди deque."""
    t0 = time.perf_counter()
    if not is_walkable(grid, *start) or not is_walkable(grid, *goal):
        return None, set(), (time.perf_counter() - t0) * 1000.0

    queue = deque([start])
    visited = {start}
    parent = {}

    while queue:
        cur = queue.popleft()
        if cur == goal:
            return reconstruct(parent, goal), visited, (time.perf_counter() - t0) * 1000.0

        for nxt in get_neighbors(grid, cur):
            if nxt not in visited:
                visited.add(nxt)
                parent[nxt] = cur
                queue.append(nxt)

    return None, visited, (time.perf_counter() - t0) * 1000.0
