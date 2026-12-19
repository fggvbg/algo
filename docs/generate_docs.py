"""Сборка HTML-документации модулей проекта Algo с помощью встроенного pydoc."""

import importlib
import pydoc
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
API_DIR = ROOT_DIR / "docs" / "api"
MODULES = ("config", "maps", "algorithms", "benchmark", "io_handler", "game", "main")


class PortableHTMLDoc(pydoc.HTMLDoc):
    """Формирует только ссылки, доступные в локальной копии репозитория."""

    def filelink(self, url, path):
        name = Path(path).name
        return f'<a href="../../{name}">{name}</a>'

    def modulelink(self, module):
        if module.__name__ in MODULES:
            return super().modulelink(module)
        return self.escape(module.__name__)


def main() -> None:
    """Генерирует HTML-справочник API в ``docs/api/`` без сторонних зависимостей."""
    API_DIR.mkdir(parents=True, exist_ok=True)
    sys.path.insert(0, str(ROOT_DIR))
    renderer = PortableHTMLDoc()
    for name in MODULES:
        module = importlib.import_module(name)
        page = renderer.page(f"module {name}", renderer.docmodule(module))
        page = page.replace('href="."', 'href="../build/html/index.html"')
        (API_DIR / f"{name}.html").write_text(page, encoding="utf-8")


if __name__ == "__main__":
    main()
