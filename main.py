"""Единая точка входа в программный комплекс поиска пути A*."""

import argparse

from benchmark import run_benchmark
from game import play_game
from io_handler import init_console


def parse_args():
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
    args = parse_args()
    init_console()

    if args.benchmark_only:
        run_benchmark(wait_for_enter=False)
        return

    if not args.play_only:
        run_benchmark(wait_for_enter=True)

    play_game()


if __name__ == "__main__":
    main()
