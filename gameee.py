import heapq
import msvcrt
import os
import random
import sys
import time
from collections import deque

try:
    import winsound
    HAS_SOUND = True
except ImportError:
    HAS_SOUND = False

# Включаем поддержку ANSI-последовательностей в Windows cmd.exe (чтобы экран не моргал)
os.system("")

DIRS = {
    "w": (0, -1),
    "s": (0, 1),
    "a": (-1, 0),
    "d": (1, 0),
}

ARROWS = {
    b"H": (0, -1),
    b"P": (0, 1),
    b"K": (-1, 0),
    b"M": (1, 0),
}

MAP_NAMES = {
    1: "Извилистый лабиринт 17x17 (Recursive Backtracker)",
    2: "Открытое поле 15x15 с U-образной ловушкой",
    3: "Поле 15x15 с замурованным финишем (нет пути)",
    4: "Большое поле 35x35 (25% стен + змеевидный центр)",
}


def build_map(map_id):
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

        # Добавляем пару петель, чтобы у коровы были обходные пути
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

    # Прорезаем змейку через центр поля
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


def is_walkable(grid, x, y):
    return 0 <= y < len(grid) and 0 <= x < len(grid[0]) and grid[y][x] == 0


def get_neighbors(grid, pos):
    x, y = pos
    for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
        if is_walkable(grid, nx, ny):
            yield nx, ny


def reconstruct(parent, goal):
    path = [goal]
    while path[-1] in parent:
        path.append(parent[path[-1]])
    path.reverse()
    return path


def astar(grid, start, goal):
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


def dijkstra(grid, start, goal):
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


def bfs(grid, start, goal):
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


def run_benchmark():
    os.system("cls")
    print("=== СРАВНЕНИЕ АЛГОРИТМОВ ПОИСКА ПУТИ (A*, DIJKSTRA, BFS) ===")
    for map_id in (1, 2, 3, 4):
        grid, start, goal = build_map(map_id)
        repeats = 300 if map_id == 4 else 1
        stats = {}

        for name, fn in (("A*", astar), ("Dijkstra", dijkstra), ("BFS", bfs)):
            total_ms = 0.0
            path, visited = None, set()
            for _ in range(repeats):
                path, visited, ms = fn(grid, start, goal)
                total_ms += ms
            stats[name] = (path, visited, total_ms / repeats)

        bfs_nodes = len(stats["BFS"][1])
        print(f"\nКарта {map_id}: {MAP_NAMES[map_id]} | S={start} E={goal}")
        sep = "+------------+-----------+--------+-----------+--------------------+------------+"
        print(sep)
        print("| Алгоритм   | Статус    | Длина  | Узлов     | Сокращение от BFS  | Время, мс  |")
        print(sep)
        for name in ("A*", "Dijkstra", "BFS"):
            path, visited, avg_ms = stats[name]
            status = "найден" if path else "нет пути"
            length = str(len(path) - 1) if path else "—"
            red = ((bfs_nodes - len(visited)) / bfs_nodes * 100.0) if bfs_nodes else 0.0
            print(
                f"| {name:<10} | {status:<9} | {length:<6} | {len(visited):<9} | {red:+17.1f}% | {avg_ms:<10.4f} |"
            )
        print(sep)

    input("\nНажми Enter, чтобы запустить игру...")


def poll_key():
    if not msvcrt.kbhit():
        return None, None
    ch = msvcrt.getch()
    if ch in (b"\x00", b"\xe0"):
        ext = msvcrt.getch()
        return "move", ARROWS.get(ext)
    c = ch.decode("latin-1", errors="ignore").lower()
    if c in DIRS:
        return "move", DIRS[c]
    return c, None


def play_game():
    map_id = 1
    grid, cow, wolf = build_map(map_id)
    last_dir = (1, 0)
    blink_aim = False
    blink_ready_at = 0.0
    wolf_interval = 0.35
    next_wolf_move = time.perf_counter() + wolf_interval
    status = "Убегай от Волка! Он бежит в реальном времени по A*."
    game_over = False

    os.system("cls")

    while True:
        now = time.perf_counter()
        path, visited, _ = astar(grid, wolf, cow)
        path_set = set(path) if path else set()

        # Движение волка в реальном времени по таймеру
        if not game_over and now >= next_wolf_move:
            next_wolf_move = now + wolf_interval
            if path and len(path) > 1:
                wolf = path[1]
                if wolf == cow:
                    game_over = True
                    status = "ПОРАЖЕНИЕ! Волк догнал корову. Жми R для рестарта или Q для выхода."
                    if HAS_SOUND:
                        winsound.Beep(220, 250)
            elif not path:
                status = "Путь не найден! Волк замурован."

        cd_left = max(0.0, blink_ready_at - now)
        blink_text = (
            "ПРИЦЕЛ (жми W/A/S/D)"
            if blink_aim
            else ("ГОТОВ" if cd_left == 0 else f"КД {cd_left:.1f}с")
        )

        # Перерисовываем экран с позиции (1, 1) без мигания
        buf = ["\033[H"]
        buf.append(f"=== A* ПОГОНЯ: КОРОВА (P) vs ВОЛК (M) | Карта {map_id}/4 ===          \n")
        buf.append(f"Статус: {status:<65}\n")
        buf.append(
            f"Blink [C]: {blink_text:<22} | Узлов A*: {len(visited):<4} | "
            f"Длина пути: {str(len(path) - 1) if path else 'НЕТ':<5}\n"
        )
        buf.append("-" * 65 + "\n")

        for y, row in enumerate(grid):
            line = []
            for x, cell in enumerate(row):
                pt = (x, y)
                if pt == cow and pt == wolf:
                    line.append("X")
                elif pt == cow:
                    line.append("P")
                elif pt == wolf:
                    line.append("M")
                elif cell == 1:
                    line.append("#")
                elif pt in path_set:
                    line.append("*")
                elif pt in visited:
                    line.append("o")
                else:
                    line.append(".")
            buf.append(" ".join(line) + "\n")

        buf.append("-" * 65 + "\n")
        buf.append("P Корова | M Волк | * маршрут A* | o проверено A* | # стена     \n")
        buf.append("[WASD/Стрелки] шаг | [C] блинк | [F] стена | [1-4] карта | [B] таблица | [R] рестарт | [Q] выход\n")
        sys.stdout.write("".join(buf))
        sys.stdout.flush()

        cmd, direction = poll_key()
        if cmd is not None:
            if cmd == "q":
                os.system("cls")
                break
            if cmd == "b":
                run_benchmark()
                os.system("cls")
                next_wolf_move = time.perf_counter() + wolf_interval
                continue
            if cmd in ("1", "2", "3", "4"):
                map_id = int(cmd)
                grid, cow, wolf = build_map(map_id)
                blink_aim = False
                blink_ready_at = 0.0
                game_over = False
                next_wolf_move = time.perf_counter() + wolf_interval
                status = f"Загружена карта {map_id}."
                os.system("cls")
                continue
            if cmd == "r":
                grid, cow, wolf = build_map(map_id)
                blink_aim = False
                blink_ready_at = 0.0
                game_over = False
                next_wolf_move = time.perf_counter() + wolf_interval
                status = "Раунд перезапущен!"
                os.system("cls")
                continue

            if not game_over:
                if cmd == "c":
                    if cd_left > 0:
                        status = f"Blink перезаряжается ({cd_left:.1f}с)!"
                    else:
                        blink_aim = not blink_aim
                        status = "Выбери направление блинка (WASD/Стрелки)!" if blink_aim else "Блинк отменён."
                elif cmd == "f":
                    tx, ty = cow[0] + last_dir[0], cow[1] + last_dir[1]
                    if 0 < tx < len(grid[0]) - 1 and 0 < ty < len(grid) - 1 and (tx, ty) != wolf:
                        grid[ty][tx] = 0 if grid[ty][tx] == 1 else 1
                        status = "Поставлена стена! Маршрут A* перестроен." if grid[ty][tx] == 1 else "Стена сломана!"
                    else:
                        status = "Нельзя менять внешнюю границу или клетку с волком."
                elif cmd == "move" and direction is not None:
                    dx, dy = direction
                    last_dir = (dx, dy)
                    if blink_aim:
                        blink_aim = False
                        target = cow
                        for _ in range(3):
                            nx, ny = target[0] + dx, target[1] + dy
                            if not is_walkable(grid, nx, ny):
                                break
                            target = (nx, ny)
                        if target != cow:
                            cow = target
                            blink_ready_at = time.perf_counter() + 3.0
                            status = "МУУУ! Blink выполнен!"
                            if HAS_SOUND:
                                winsound.Beep(520, 90)
                        else:
                            status = "Вплотную стена — блинк не сработал."
                    else:
                        nx, ny = cow[0] + dx, cow[1] + dy
                        if is_walkable(grid, nx, ny):
                            cow = (nx, ny)
                            if cow == wolf:
                                game_over = True
                                status = "ПОРАЖЕНИЕ! Ты набежал на волка. Жми R!"
                        else:
                            status = "Там стена!"

        time.sleep(0.03)


if __name__ == "__main__":
    run_benchmark()
    play_game()
