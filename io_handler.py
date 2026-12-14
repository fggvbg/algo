"""Слой консольного ввода-вывода, буферизованной отрисовки и звукового оповещения."""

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
    """Активирует поддержку ANSI-последовательностей в Windows cmd.exe."""
    os.system("")


def clear_screen() -> None:
    """Полная очистка экрана консоли."""
    os.system("cls" if os.name == "nt" else "clear")


def play_beep() -> None:
    """Воспроизводит звуковой сигнал поражения при доступности winsound."""
    if HAS_SOUND:
        winsound.Beep(BEEP_FREQ_HZ, BEEP_DURATION_MS)


def poll_key():
    """Неблокирующее чтение нажатой клавиши. Возвращает (команда, направление)."""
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
    """Перерисовывает игровой экран с позиции (1, 1) без мерцания через строковый буфер."""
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
