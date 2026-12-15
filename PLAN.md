# PLAN — План доработки и подготовки проекта к сдаче

## Этап 0. Базовая фиксация и документация процесса (выполнено)
- [x] Разведка кодовой базы (`main.py`, `config.py`, `maps.py`, `algorithms.py`, `io_handler.py`, `benchmark.py`, `game.py`, `README.md`).
- [x] Инициализация Git-репозитория (`main`) и стартовый коммит `chore: initial import from pathfinder_modular` (`15c0be4`).
- [x] Формирование `SPEC.md`, `PLAN.md`, `PROGRESS.md` на основе кода и ГОСТ-ТЗ.

## Этап 1. Гигиена репозитория и документация ТЗ (выполнено)
- [x] Сверить локальный `C:\Projects\algo_lab` с GitHub `fggvbg/algo`.
- [x] Добавить `.gitignore` (исключить `__pycache__/`, `*.pyc`, временные/IDE-файлы — требование п. 4.1.7 и п. 6 ТЗ).
- [x] Обновить `ТЗ_Поиск_пути_A_star_ГОСТ_34_602_2020-v2.docx` (добавить требования `FR-014`/`NFR-009` по `unittest` и `tests/`) и скопировать актуальную копию в `docs/`.

## Этап 2. Автоматические тесты по TDD (`tests/` на `unittest`, выполнено)
- [x] Создать набор тестов на стандартной библиотеке `unittest` (без нарушения требования NFR-004 о нулевых внешних зависимостях) с минимум одним отдельным тестом на каждую функцию всех модулей проекта (`22` теста в `tests/test_*.py`).

## Этап 3. Минимальные фиксы через `qwen4_draft` (выполнено)
- [x] Добавить валидацию `map_id` (`ValueError` при `isinstance(map_id, bool) or map_id not in (1, 2, 3, 4)`) в `maps.build_map()`.
- [x] В `game.play_game()` отключить лишний пересчёт `astar()` при `game_over == True` и сбрасывать `last_dir = (1, 0)` при смене карты (`1`–`4`) и рестарте (`r`).

## Этап 4. Финальная верификация, ревью и коммит (выполнено)
- [x] Прогнать полный набор тестов через `qwen4_check` (`python -m unittest discover -s tests -v`), `python -m py_compile` и `python main.py --benchmark-only`.
- [x] Проверить `git diff` в чистом контексте по `SPEC.md`, обновить `PROGRESS.md` и закоммитить изменения.

## Этап 5. Системы документирования и релиз `v1.0.0` (выполнено)
- [x] Добавить/обновить подробные Google Style docstrings во всех 7 модулях (`config.py`, `maps.py`, `algorithms.py`, `benchmark.py`, `io_handler.py`, `game.py`, `main.py`).
- [x] Настроить автогенерацию HTML-документации `pydoc` в `docs/api/` (`python docs/generate_docs.py`) и конфигурацию `mkdocs.yml`.
- [x] Переписать `DOCS.md` (архитектура, контракты, формат карт, A* и `h * 1.001`, сборка документации) и добавить раздел «Документация» в `README.md`.
- [x] Повторно прогнать `python -m unittest discover -s tests -v`, зафиксировать коммиты в `main` и создать аннотированный тег `v1.0.0`.
