"""Сборка из корня проекта командой python docs/build_docs.py."""

import ast
import shutil
import subprocess
import sys
from html.parser import HTMLParser
from tempfile import TemporaryDirectory
from urllib.parse import unquote, urlsplit

from generate_docs import API_DIR, MODULES, ROOT_DIR, main as generate_pydoc

HTML = ROOT_DIR / "docs/build/html"


class LocalLinks(HTMLParser):
    def __init__(self, page):
        super().__init__()
        self.page = page

    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key not in ("href", "src") or not value:
                continue
            url = urlsplit(value)
            if not url.scheme and not url.netloc and url.path:
                target = self.page.parent / unquote(url.path)
                if not target.is_file():
                    raise ValueError(f"{self.page}: нет файла {value}")


def check_pages():
    for folder in (HTML, API_DIR):
        for page in folder.rglob("*.html"):
            LocalLinks(page).feed(page.read_text(encoding="utf-8"))

    for name in MODULES:
        source = (ROOT_DIR / f"{name}.py").read_text(encoding="utf-8")
        sphinx = (HTML / f"{name}.html").read_text(encoding="utf-8")
        pydoc = (API_DIR / f"{name}.html").read_text(encoding="utf-8")
        for node in ast.parse(source).body:
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and not node.name.startswith("_"):
                if f'id="{name}.{node.name}"' not in sphinx or f'name="-{node.name}"' not in pydoc:
                    raise ValueError(f"Нет описания {name}.{node.name}")


def main():
    # Даже с -E -a Sphinx может подхватить старый searchindex.js.
    with TemporaryDirectory() as output:
        subprocess.run(
            [sys.executable, "-m", "sphinx", "-E", "-a", "-W", "-b", "html",
             "-d", output + "/cache", "docs/sphinx", output + "/html"],
            cwd=ROOT_DIR, check=True,
        )
        shutil.copytree(output + "/html", HTML, dirs_exist_ok=True)
    # Стабильное форматирование шаблонов Sphinx для Git.
    for pattern in ("**/*.html", "_static/alabaster.css"):
        for page in HTML.glob(pattern):
            lines = page.read_text(encoding="utf-8").splitlines()
            page.write_text("".join(line.rstrip() + "\n" for line in lines), encoding="utf-8")
    generate_pydoc()
    check_pages()
    subprocess.run([sys.executable, "-m", "mkdocs", "build", "--strict"], cwd=ROOT_DIR, check=True)


if __name__ == "__main__":
    main()
