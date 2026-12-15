"""Слой консольного ввода-вывода, буферизованной отрисовки и звукового оповещения.

Модуль изолирует все платформозависимые вызовы (``msvcrt``, ``winsound``,
``os.system``), обеспечивая неблокирующий опрос клавиатуры, перерисовку экрана
без мерцания через ANSI-последовательность ``\\033[H`` и отказоустойчивый
звуковой сигнал при поражении.
"""

import os
import sys

from config import ARROWS, BEEP_DURATION_MS, BEEP_FREQ_HZ, DIRS, HAS_SOUND

try:
    import msvcrt
except ImportError:
    msvcrt = None

if HAS_SOUND:
    import winsound


def init_console() -> None:
    """Активирует поддержку ANSI-последовательностей в консоли Windows.

    Выполняет ``os.system("")``, что переводит ``cmd.exe`` в режим обработки
    виртуального терминала для корректной работы ``\\033[H``.

    Returns:
        None
    """
    os.system("")


def clear_screen() -> None:
    """Выполняет полную очистку экрана консоли.

    Использует команду ``cls`` в Windows (``os.name == "nt"``) и ``clear``
    в POSIX-системах.

    Returns:
        None
    """
    os.system("cls" if os.name == "nt" else "clear")


def play_beep() -> None:
    """Воспроизводит звуковой сигнал поражения при доступности ``winsound``.

    Если ``HAS_SOUND == False`` (например, вне Windows), завершается без
    действий и без генерации исключений.

    Returns:
        None
    """
    if HAS_SOUND:
        winsound.Beep(BEEP_FREQ_HZ, BEEP_DURATION_MS)


def poll_key():
    """Выполняет неблокирующее чтение нажатой клавиши клавиатуры.

    Поддерживает клавиши ``WASD``, стрелки (``msvcrt`` extended codes
    ``\\x00`` / ``\\xe0``) и одиночные символьные команды (``F``, ``1..4``,
    ``B``, ``R``, ``Q``). Вне Windows или при пустом буфере возвращает
    ``(None, None)``.

    Returns:
        tuple[str | None, tuple[int, int] | None]: Пара ``(cmd, direction)``,
            где для движения ``cmd == "move"`` и ``direction == (dx, dy)``
            (либо ``None`` для неизвестного scan-кода стрелки), а для прочих
            клавиш ``cmd`` — строковый код символа в нижнем регистре и
            ``direction is None``.
    """
    if msvcrt is None or not msvcrt.kbhit():
        return None, None
    ch = msvcrt.getch()
    if ch in (b"\x00", b"\xe0"):
        ext = msvcrt.getch()
        return "move", ARROWS.get(ext)
    c = ch.decode("latin-1", errors="ignore").lower()
    if c in DIRS:
        return "move", DIRS[c]
    return c, None


def render_frame(grid, cow, wolf, path, visited, map_id: int, status: str) -> None:
    """Перерисовывает игровой экран с позиции ``(1, 1)`` без мерцания.

    Собирает весь кадр (заголовок, статус, телеметрию A*, символьную сетку и
    легенду управления) в единый строковый буфер с префиксом ``\\033[H`` и
    выводит его за один вызов ``sys.stdout.write()`` с ``flush()``.

    Args:
        grid (list[list[int]]): Двумерная матрица сетки ``grid[y][x]``.
        cow (tuple[int, int]): Текущие координаты игрока (Коровы ``P``).
        wolf (tuple[int, int]): Текущие координаты агента (Волка ``M``).
        path (list[tuple[int, int]] | None): Кратчайший маршрут от Волка к
            Корове или ``None``, если путь отсутствует.
        visited (set[tuple[int, int]]): Множество узлов, проверенных A*.
        map_id (int): Номер текущей карты (``1..4``).
        status (str): Текстовая строка текущего статуса игры.

    Returns:
        None
    """
    path_set = set(path) if path else set()
    buf = ["\033[H"]
    buf.append(f"=== A* ПОГОНЯ: КОРОВА (P) vs ВОЛК (M) | Карта {map_id}/4 ===          \n")
    buf.append(f"Статус: {status:<65}\n")
    buf.append(
        f"Узлов A*: {len(visited):<4} | "
        f"Длина пути: {str(len(path) - 1) if path else 'НЕТ':<5} | "
        f"Ставь/ломай стены на [F]\n"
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
    buf.append("[WASD/Стрелки] шаг | [F] стена | [1-4] карта | [B] таблица | [R] рестарт | [Q] выход\n")
    sys.stdout.write("".join(buf))
    sys.stdout.flush()
