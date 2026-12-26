"""Настройки справочника API проекта Algo."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

project = "Algo — поиск пути"
language = "ru"
extensions = [
    "sphinx.ext.autodoc",
    "sphinx.ext.napoleon",
    "sphinx.ext.viewcode",
    "sphinx.ext.intersphinx",
]
autodoc_member_order = "bysource"
html_theme = "alabaster"
html_show_sphinx = False
html_show_copyright = False
html_show_sourcelink = False
# Локальный поиск использует searchindex.js без fetch для локальных страниц.
html_show_search_summary = False
