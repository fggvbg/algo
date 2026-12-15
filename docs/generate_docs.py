"""Сборка HTML-документации модулей проекта Algo с помощью встроенного pydoc."""

import os
import pydoc
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
API_DIR = ROOT_DIR / "docs" / "api"
MODULES = ("config", "maps", "algorithms", "benchmark", "io_handler", "game", "main")


def main() -> None:
    """Генерирует HTML-справочник API в ``docs/api/`` без сторонних зависимостей."""
    API_DIR.mkdir(parents=True, exist_ok=True)
    sys.path.insert(0, str(ROOT_DIR))
    os.chdir(API_DIR)
    for mod in MODULES:
        pydoc.writedoc(mod)


if __name__ == "__main__":
    main()
