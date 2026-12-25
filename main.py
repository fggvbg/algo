"""Единая точка входа в программный комплекс поиска пути A*.

Модуль разбирает аргументы командной строки и запускает выбранный режим работы:
сравнительный бенчмарк алгоритмов, интерактивную консольную симуляцию или оба
режима последовательно.
"""

import argparse
import sys

from benchmark import run_benchmark
from game import play_game
from io_handler import init_console, keyboard_mode


def parse_args():
    """Определяет режим запуска по аргументам командной строки.

    Поддерживает флаги ``--benchmark-only`` и ``--play-only``!

    Returns:
        argparse.Namespace: Объект с булевыми атрибутами ``benchmark_only``
            и ``play_only``.
    """
    parser = argparse.ArgumentParser(
        description="ПК поиска пути на 2D-сетке (A*, Dijkstra, BFS)"
    )
    parser.add_argument(
        "--benchmark-only",
        action="store_true",
        help="Выполнить только сравнительный бенчмарк без запуска игры",
    )
    parser.add_argument(
        "--play-only",
        action="store_true",
        help="Запустить сразу интерактивную игру без стартового бенчмарка",
    )
    return parser.parse_args()


def main() -> None:
    """Точка входа: инициализирует консоль и запускает бенчмарк и/или игру.

    Для игры нужен интерактивный терминал. В режиме ``--benchmark-only``
    ввод с клавиатуры не требуется.

    Последовательность работы:
        1. Активирует поддержку ANSI-последовательностей через ``init_console()``.
        2. При ``--benchmark-only`` выполняет ``run_benchmark(wait_for_enter=False)`` и завершается.
        3. Если не указан ``--play-only``, запускает ``run_benchmark(wait_for_enter=True)``.
        4. Запускает интерактивную симуляцию ``play_game()``.

    Returns:
        None
    """
    init_console()
    args = parse_args()

    if args.benchmark_only:
        run_benchmark(wait_for_enter=False)
        return

    if not sys.stdin.isatty():
        raise SystemExit("Для игры откройте терминал или укажите --benchmark-only.")

    if not args.play_only:
        run_benchmark(wait_for_enter=True)

    with keyboard_mode():
        play_game()


if __name__ == "__main__":
    main()
