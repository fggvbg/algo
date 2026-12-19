"""Слой консольного ввода-вывода, буферизованной отрисовки и звукового оповещения.

Модуль изолирует все платформозависимые вызовы (``msvcrt``, ``winsound``,
``os.system``), обеспечивая неблокирующий опрос клавиатуры, перерисовку экрана
без мерцания через ANSI-последовательность ``\\033[H`` и отказоустойчивый
звуковой сигнал при поражении.
"""

import os
import sys
from contextlib import contextmanager
from select import select

from config import ARROWS, BEEP_DURATION_MS, BEEP_FREQ_HZ, DIRS, HAS_SOUND

try:
    import msvcrt
except ImportError:
    msvcrt = None

if HAS_SOUND:
    import winsound


def init_console() -> None:
    """Настраивает вывод UTF-8 и включает ANSI в консоли Windows."""
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    if os.name == "nt":
        os.system("")


@contextmanager
def keyboard_mode():
    """Включает посимвольный ввод на POSIX до выхода из игрового цикла.

    Восстанавливает параметры терминала и при прерывании игры через Ctrl+C.
    В Windows чтение через ``msvcrt`` не требует перенастройки терминала.
    """
    if os.name != "posix":
        yield
        return

    import termios
    import tty

    fd = sys.stdin.fileno()
    saved = termios.tcgetattr(fd)
    try:
        tty.setcbreak(fd, termios.TCSANOW)
        yield
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, saved)


def clear_screen() -> None:
    """Очищает терминал, пропуская перенаправленный вывод."""
    if not sys.stdout.isatty():
        return
    if os.name == "nt":
        os.system("cls")
    else:
        sys.stdout.write("\033[2J\033[H")
        sys.stdout.flush()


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

    В Windows читает коды ``msvcrt``, в Linux и macOS — байты терминала
    в режиме ``keyboard_mode()``. Поддерживает WASD, стрелки и команды игры.
    При пустом буфере возвращает ``(None, None)``.

    Returns:
        tuple[str | None, tuple[int, int] | None]: Пара ``(cmd, direction)``,
            где для движения ``cmd == "move"`` и ``direction == (dx, dy)``
            (либо ``None`` для неизвестного scan-кода стрелки), а для прочих
            клавиш ``cmd`` — строковый код символа в нижнем регистре и
            ``direction is None``.
    """
    if msvcrt is not None:
        if not msvcrt.kbhit():
            return None, None
        ch = msvcrt.getch()
        if ch in (b"\x00", b"\xe0"):
            return "move", ARROWS.get(msvcrt.getch())
    else:
        if os.name != "posix" or not sys.stdin.isatty():
            return None, None
        fd = sys.stdin.fileno()
        if not select([fd], [], [], 0)[0]:
            return None, None
        ch = os.read(fd, 1)
        if not ch or ch == b"\x04":
            return "q", None
        if ch == b"\x1b":
            # Стрелки передаются как ESC [ A..D или ESC O A..D.
            if not select([fd], [], [], 0.02)[0] or os.read(fd, 1) not in (b"[", b"O"):
                return None, None
            if not select([fd], [], [], 0.02)[0]:
                return None, None
            key = {b"A": "w", b"B": "s", b"C": "d", b"D": "a"}.get(os.read(fd, 1))
            return ("move", DIRS[key]) if key else (None, None)
    c = ch.decode("ascii", errors="ignore").lower()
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
