"""Подсистема сравнительного бенчмаркинга алгоритмов A*, Dijkstra и BFS."""

from algorithms import astar, bfs, dijkstra
from config import BENCHMARK_REPEATS_MAP4, MAP_NAMES
from io_handler import clear_screen
from maps import build_map


def collect_benchmark_stats():
    """Собирает метрики производительности всех трёх алгоритмов на картах 1..4."""
    results = {}
    for map_id in (1, 2, 3, 4):
        grid, start, goal = build_map(map_id)
        repeats = BENCHMARK_REPEATS_MAP4 if map_id == 4 else 1
        stats = {}

        for name, fn in (("A*", astar), ("Dijkstra", dijkstra), ("BFS", bfs)):
            total_ms = 0.0
            path, visited = None, set()
            for _ in range(repeats):
                path, visited, ms = fn(grid, start, goal)
                total_ms += ms
            stats[name] = (path, visited, total_ms / repeats)

        results[map_id] = (start, goal, stats)
    return results


def run_benchmark(wait_for_enter: bool = True) -> None:
    """Запускает бенчмарк и выводит сравнительные таблицы в консоль."""
    clear_screen()
    print("=== СРАВНЕНИЕ АЛГОРИТМОВ ПОИСКА ПУТИ (A*, DIJKSTRA, BFS) ===")
    all_results = collect_benchmark_stats()

    for map_id, (start, goal, stats) in all_results.items():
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

    if wait_for_enter:
        input("\nНажми Enter, чтобы запустить игру...")
