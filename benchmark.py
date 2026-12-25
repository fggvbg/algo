"""Подсистема сравнительного бенчмаркинга алгоритмов A*, Dijkstra и BFS.

Модуль выполняет прогон всех трёх алгоритмов на эталонных картах ``1..4``,
усредняет время на карте 4 по ``BENCHMARK_REPEATS_MAP4`` запускам и выводит
сводные таблицы сравнения в консоль.
"""

from algorithms import astar, bfs, dijkstra
from config import BENCHMARK_REPEATS_MAP4, MAP_NAMES
from io_handler import clear_screen
from maps import build_map


def collect_benchmark_stats():
    """Собирает метрики производительности алгоритмов A*, Dijkstra и BFS.

    Выполняет по одному прогону на картах ``1..3`` и
    ``BENCHMARK_REPEATS_MAP4`` прогонов на карте ``4`` для усреднения времени.

    Returns:
        dict[int, tuple[tuple[int, int], tuple[int, int], dict[str, tuple]]]:
            Словарь вида ``{map_id: (start, goal, stats)}``, где ``stats`` —
            словарь ``{algo_name: (path, visited, avg_ms)}`` для ``"A*"``,
            ``"Dijkstra"`` и ``"BFS"``, соответствующий единому контракту
            поиска ``(path, visited, elapsed_ms)``.
    """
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
    """Запускает сравнительный бенчмарк и печатает таблицы в консоль.

    Для каждой из карт ``1..4`` выводит статус поиска, длину пути, число
    обработанных клеток (включая старт и достигнутую цель), процент
    сокращения их числа относительно BFS и
    среднее время расчёта в миллисекундах.

    Args:
        wait_for_enter (bool): Если ``True``, ожидает нажатия ``Enter`` после
            вывода всех таблиц перед переходом в игровой режим.

    Returns:
        None
    """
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
