# ПК поиска пути A*

Модульный консольный программный комплекс для поиска кратчайшего пути на
двумерной 4-связной сетке с препятствиями. Реализует алгоритмы **A\***,
**Дейкстры** и **BFS**, сравнительный бенчмарк на четырёх детерминированных
картах и интерактивную симуляцию преследования «Корова (P) против Волка (M)».

Версия написана на **Python 3.8+** и использует **только стандартную
библиотеку** — установка пакетов через `pip` не требуется.

## Возможности

- детерминированная генерация 4 эталонных карт;
- A\* с манхэттенской эвристикой и разрешением равенств `h * 1.001`;
- эталонные реализации Дейкстры и BFS с единым контрактом
  `(path, visited, elapsed_ms)`;
- сравнительный бенчмарк с усреднением времени и процентом сокращения
  исследованных узлов относительно BFS;
- интерактивный цикл реального времени: волк пересчитывает маршрут по A\*
  и делает шаг по таймеру, корова управляется игроком;
- динамические стены: установка и разрушение клетки перед коровой по клавише
  `F` с немедленным перестроением маршрута;
- буферизованная отрисовка через ANSI-последовательность `\033[H` без
  мерцания экрана;
- звуковое оповещение при поимке коровы (при наличии `winsound`);
- CLI-режимы `--benchmark-only` и `--play-only`.

## Быстрый запуск

После скачивания проекта **интернет и `pip install` не нужны**. Для программы
и всех 100 тестов достаточно Python 3.8+. Готовая документация Sphinx
открывается в браузере без установки Python и Sphinx.

### Windows (cmd или PowerShell 5.1)

Выполняйте команды по одной строке. Если Windows не находит `python`,
попробуйте заменить его на `py -3`.

**1. Скачайте проект целиком и перейдите в его папку.** Выберите один способ.

Если установлен Git, откройте терминал в папке, где хотите сохранить проект.

```text
git clone https://github.com/fggvbg/algo.git
cd algo
```

Если папка `algo` уже содержит старую копию, используйте вместо этих команд
новое имя папки.

```text
git clone https://github.com/fggvbg/algo.git algo_new
cd algo_new
```

Без Git откройте [репозиторий](https://github.com/fggvbg/algo), выберите
**Code → Download ZIP** и полностью распакуйте архив. Откройте терминал
в папке `algo-main`, где лежит `main.py`, и переходите к шагу 2.

**Не скачивайте `index.html` отдельно.** Для работы справочника нужны
остальные страницы, стили и скрипты из `docs/build/html/`.

**2. Запустите все 100 юнит-тестов.** В конце вывода должны появиться
`Ran 100 tests` и `OK`.

```text
python -m unittest discover -s tests -v
```

**3. Запустите программу.** Для большой карты рекомендуется окно терминала
от 90 столбцов и 44 строк. После бенчмарка нажмите Enter для перехода в игру.
Чтобы выйти и вернуться в терминал, нажмите Q в английской раскладке.

```text
python main.py
```

При желании запустите только бенчмарк.

```text
python main.py --benchmark-only
```

Чтобы сразу перейти в игру, выполните отдельную команду.

```text
python main.py --play-only
```

**4. Откройте [офлайн-документацию Sphinx](docs/build/html/index.html) из папки проекта.**

```text
start docs\build\html\index.html
```

### Linux и macOS

Выполните шаги 1–3, заменив `python` на `python3`. Для шага 4 выберите
команду своей системы.

**Linux**

```sh
xdg-open docs/build/html/index.html
```

**macOS**

```sh
open docs/build/html/index.html
```

На любой ОС справочник также можно открыть двойным щелчком по
`docs/build/html/index.html` в распакованном проекте.

## Структура проекта

```
.
├── main.py          # единая точка входа, argparse, выбор режима
├── config.py        # константы, клавиши, тайминги, HAS_SOUND
├── maps.py          # генерация 4 карт, is_walkable(), get_neighbors()
├── algorithms.py    # reconstruct(), astar(), dijkstra(), bfs()
├── benchmark.py     # collect_benchmark_stats(), run_benchmark()
├── io_handler.py    # init_console(), keyboard_mode(), clear_screen(),
│                    # play_beep(), poll_key(), render_frame()
├── game.py          # play_game(): цикл реального времени
├── tests/           # 18 файлов по функциям и отдельный test_config.py
├── README.md
└── .gitignore
```

Монолитный прототип `gameee.py` удалён; его история сохранена в Git. Новая
версия разделена на 7 модулей с односторонними зависимостями — от
конфигурации и модели к алгоритмам, вводу-выводу и точке входа.

### Назначение модулей

| Модуль | Назначение | Зависимости |
|---|---|---|
| `config.py` | `DIRS`, `ARROWS`, `MAP_NAMES`, `WOLF_INTERVAL_SEC`, `FRAME_DELAY_SEC`, `BENCHMARK_REPEATS_MAP4`, `BEEP_FREQ_HZ`, `BEEP_DURATION_MS`, `HAS_SOUND` | стандартная библиотека (`winsound` — опционально) |
| `maps.py` | `build_map(map_id)`, `is_walkable(grid, x, y)`, `get_neighbors(grid, pos)` | `random` |
| `algorithms.py` | `reconstruct(parent, goal)`, `astar()`, `dijkstra()`, `bfs()` | `heapq`, `time`, `collections`, `maps` |
| `io_handler.py` | `init_console()`, `keyboard_mode()`, `clear_screen()`, `play_beep()`, `poll_key()`, `render_frame()` | `os`, `sys`, `contextlib`, `select`, `termios`, `tty`, `msvcrt`, `winsound`, `config` |
| `benchmark.py` | `collect_benchmark_stats()`, `run_benchmark(wait_for_enter=True)` | `algorithms`, `maps`, `config`, `io_handler` |
| `game.py` | `play_game()` — игровой цикл, движение волка по A\*, стены, смена карт, рестарт, выход | `time`, `algorithms`, `maps`, `config`, `io_handler`, `benchmark` |
| `main.py` | разбор CLI-аргументов, `init_console()`, запуск бенчмарка и/или игры | `argparse`, `io_handler`, `benchmark`, `game` |

Ключевое архитектурное ограничение: **`algorithms.py` не импортирует
`io_handler`, `msvcrt` или `winsound`**. Алгоритмическое ядро зависит только
от `maps.py` и стандартной библиотеки, поэтому его можно тестировать и
переиспользовать независимо от консоли.

## Архитектура и взаимодействие

```
                         main.py
                            │
              ┌─────────────┴─────────────┐
              │                           │
   init_console()                argparse: режим
              │                           │
              │             ┌─────────────┴─────────────┐
              │             │                           │
              │   benchmark.run_benchmark()      game.play_game()
              │             │                           │
              │      maps.build_map()          algorithms.astar()
              │      algorithms.astar()                 │
              │      algorithms.dijkstra()      maps.get_neighbors()
              │      algorithms.bfs()                   │
              │             │                 io_handler.poll_key()
              │             │                 io_handler.render_frame()
              │             │                 io_handler.play_beep()
              │             │                           │
              └─────────────┴───────────► консоль ◄─────┘
```

Поток данных в игровом цикле:

1. `game.play_game()` вызывает `algorithms.astar(grid, wolf, cow)` на каждой
   итерации (примерно каждые 30 мс).
2. По таймеру `WOLF_INTERVAL_SEC` волк делает шаг на `path[1]`.
3. `io_handler.render_frame()` собирает весь кадр в один строковый буфер с
   префиксом `\033[H` и выводит его одним `sys.stdout.write()` + `flush()`.
4. `io_handler.poll_key()` неблокирующе читает WASD, стрелки и сервисные
   клавиши; изменения сетки по `F` учитываются A\* уже на следующей итерации.

## Управление

| Клавиша | Действие |
|---|---|
| `W`, `A`, `S`, `D` | шаг коровы вверх/влево/вниз/вправо |
| Стрелки | то же самое |
| `F` | поставить или сломать стену в клетке перед коровой (по направлению последнего выбранного движения) |
| `1`–`4` | загрузить соответствующую карту |
| `B` | открыть таблицы бенчмарка; для возврата в игру нажать Enter |
| `R` | перезапустить текущий раунд на той же карте |
| `Q` | выйти из игры |

Управление рассчитано на латинскую раскладку. В Windows стрелки читаются через
`msvcrt`, в Linux и macOS — через escape-последовательности терминала. Клавиша `F` не позволяет
изменять внешнюю рамку карты и клетку, занятую волком; при попытке выводится
предупреждение в строке статуса. Если маршрут отсутствует, волк остаётся на
месте, а статус сообщает: «Путь не найден! Волк замурован.»

## Режимы запуска

| Команда | Поведение |
|---|---|
| `python main.py` | бенчмарк на картах 1–4, ожидание Enter, затем игра |
| `python main.py --benchmark-only` | только бенчмарк, без ожидания и без игры |
| `python main.py --play-only` | сразу игра, без стартового бенчмарка |
| `python main.py --help` | справка по аргументам |
| `python -m unittest discover -s tests -v` | запуск всех модульных тестов (`unittest`) без ручного ввода |

Если указаны оба флага, приоритет имеет `--benchmark-only`.

## Бенчмарк

`benchmark.py` последовательно прогоняет A\*, Дейкстру и BFS на всех четырёх
картах. На карте 4 выполняется `BENCHMARK_REPEATS_MAP4 = 300` повторов для
усреднения времени; на картах 1–3 — один прогон. Для каждого алгоритма
выводятся статус, длина пути, число исследованных узлов, сокращение числа
узлов относительно BFS и среднее время в миллисекундах.

Эталонные результаты (длина пути и число узлов детерминированы; время зависит
от машины):

| Карта | Длина пути A\* / Dijkstra / BFS | Узлы A\* | Узлы Dijkstra | Узлы BFS | Сокращение A\* от BFS |
|---|---:|---:|---:|---:|---:|
| 1. Лабиринт 17×17 | 48 / 48 / 48 | 51 | 54 | 55 | +7,3 % |
| 2. U-ловушка 15×15 | 22 / 22 / 22 | 98 | 139 | 141 | +30,5 % |
| 3. Изолированный финиш 15×15 | нет пути | 164 | 164 | 164 | 0,0 % |
| 4. Поле 35×35 | 64 / 64 / 64 | 92 | 872 | 872 | **+89,4 %** |

Карта 1 — лабиринт Recursive Backtracker с `seed=42` и двумя дополнительными
петлями. Карта 2 — открытое поле с U-образной ловушкой. Карта 3 — финиш,
замурованный четырьмя стенами (все алгоритмы корректно возвращают «нет
пути»). Карта 4 — поле 35×35 с 25 % случайных стен (`seed=2026`) и
гарантированно прорезанным змеевидным коридором.

## Настройки

Все параметры находятся в `config.py`:

| Константа | Значение по умолчанию | Назначение |
|---|---:|---|
| `WOLF_INTERVAL_SEC` | `1.2` | интервал шага волка, секунды |
| `FRAME_DELAY_SEC` | `0.03` | задержка кадра, секунды (~30 FPS) |
| `BENCHMARK_REPEATS_MAP4` | `300` | число повторов на карте 4 |
| `BEEP_FREQ_HZ` | `220` | частота звукового сигнала, Гц |
| `BEEP_DURATION_MS` | `250` | длительность сигнала, мс |
| `HAS_SOUND` | автоопределение | `True`, если доступен `winsound` |

Чтобы изменить сложность игры, отредактируйте `WOLF_INTERVAL_SEC` (например,
`0.6` — волк быстрее, `2.0` — медленнее). Чтобы изменить скорость перерисовки,
отредактируйте `FRAME_DELAY_SEC`.

## Проверка и приёмка

Синтаксическая проверка всех модулей:

```bash
python -m py_compile config.py maps.py algorithms.py io_handler.py benchmark.py game.py main.py
```

В оболочке с раскрытием glob-шаблонов (bash/Git Bash) можно короче:

```bash
python -m py_compile *.py
```

В PowerShell/cmd.exe `*.py` не раскрывается интерпретатором, поэтому либо
перечислите файлы явно, как в первой команде, либо используйте:

```bash
python -m compileall -q config.py maps.py algorithms.py io_handler.py benchmark.py game.py main.py
```

Прогон бенчмарка без интерактивного режима:

```bash
python main.py --benchmark-only
```

### Модульные тесты

Для каждой из 18 функций выделен файл `tests/test_<имя_функции>.py`.
Внутри него каждый метод проверяет один сценарий этой функции.
В `config.py` функций нет. Отдельный файл `tests/test_config.py` проверяет
константы и доступность звука. Всего в 19 файлах 100 тестов.

| Модуль | Функция | Файл тестов | Сценариев |
|---|---|---|---:|
| `main.py` | `parse_args()` | [`tests/test_parse_args.py`](tests/test_parse_args.py) | 3 |
| `main.py` | `main()` | [`tests/test_main.py`](tests/test_main.py) | 3 |
| `maps.py` | `build_map()` | [`tests/test_build_map.py`](tests/test_build_map.py) | 12 |
| `maps.py` | `is_walkable()` | [`tests/test_is_walkable.py`](tests/test_is_walkable.py) | 6 |
| `maps.py` | `get_neighbors()` | [`tests/test_get_neighbors.py`](tests/test_get_neighbors.py) | 2 |
| `algorithms.py` | `reconstruct()` | [`tests/test_reconstruct.py`](tests/test_reconstruct.py) | 2 |
| `algorithms.py` | `astar()` | [`tests/test_astar.py`](tests/test_astar.py) | 7 |
| `algorithms.py` | `dijkstra()` | [`tests/test_dijkstra.py`](tests/test_dijkstra.py) | 7 |
| `algorithms.py` | `bfs()` | [`tests/test_bfs.py`](tests/test_bfs.py) | 7 |
| `benchmark.py` | `collect_benchmark_stats()` | [`tests/test_collect_benchmark_stats.py`](tests/test_collect_benchmark_stats.py) | 8 |
| `benchmark.py` | `run_benchmark()` | [`tests/test_run_benchmark.py`](tests/test_run_benchmark.py) | 4 |
| `io_handler.py` | `init_console()` | [`tests/test_init_console.py`](tests/test_init_console.py) | 1 |
| `io_handler.py` | `keyboard_mode()` | [`tests/test_keyboard_mode.py`](tests/test_keyboard_mode.py) | 3 |
| `io_handler.py` | `clear_screen()` | [`tests/test_clear_screen.py`](tests/test_clear_screen.py) | 2 |
| `io_handler.py` | `play_beep()` | [`tests/test_play_beep.py`](tests/test_play_beep.py) | 2 |
| `io_handler.py` | `poll_key()` | [`tests/test_poll_key.py`](tests/test_poll_key.py) | 5 |
| `io_handler.py` | `render_frame()` | [`tests/test_render_frame.py`](tests/test_render_frame.py) | 2 |
| `game.py` | `play_game()` | [`tests/test_play_game.py`](tests/test_play_game.py) | 14 |
| `config.py` | Константы и инициализация | [`tests/test_config.py`](tests/test_config.py) | 10 |

[Полный список сценариев и результаты запуска](docs/TEST_REPORT.md)

Чтобы проверить только `poll_key()`, выполните `python -m unittest tests.test_poll_key -v`.
Для запуска всех тестов из корня проекта выполните

```bash
python -m unittest discover -s tests -v
```

Критерии корректности:

- все модульные тесты в `tests/` проходят автономно без ошибок;
- длины путей A\*, Дейкстры и BFS совпадают на картах 1, 2 и 4 (48, 22, 64);
- на карте 3 все алгоритмы завершаются со статусом «нет пути»;
- сокращение числа узлов A\* относительно BFS на карте 4 не менее 80 %
  (эталон — 89,4 %);
- время расчёта A\* на сетке до 35×35 — менее 10 мс;
- `F` на линии маршрута ставит стену и мгновенно перестраивает маршрут;
- попытка изменить внешнюю рамку или клетку волка блокируется;
- после поражения `R` перезапускает раунд, `1`–`4` меняют карту, `Q` выходит;
- при отсутствии `winsound` игра работает без звука и без исключений.

## Примечания и ограничения

- В Linux и macOS игра использует `termios`, `tty` и `select`. Ввод без
  Enter действует на время игры. При выходе параметры терминала восстанавливаются.
- Без модуля `winsound` поимка коровы не сопровождается звуком.
- Отрисовка использует ANSI-последовательность `\033[H`; `init_console()`
  включает поддержку ANSI в `cmd.exe`. При перенаправлении вывода в файл
  управляющие коды останутся в тексте.
- Карта 3 специально не имеет пути — это проверка граничного состояния, а не
  ошибка.
- Игра и тесты используют стандартную библиотеку Python. В [отчёте unittest](docs/TEST_REPORT.md) методы сгруппированы по файлам.
- Опциональный графический контур Unity (ветка `unity-project`) в поставку
  данной ветки `main` не входит.
  

## Выбор и сравнение средств разработки

**PyCharm — основная IDE разработки.** В проекте на Python 3 она объединяет
редактирование семи модулей, отладку игры и запуск тестов.

- Умное автодополнение подсказывает параметры функций, а статический анализ отмечает неверные аргументы и неиспользуемые импорты.
- Встроенный отладчик позволяет поставить точку останова (breakpoint) в `astar`, просмотреть переменные и стек вызовов.
- Инструменты Git показывают diff, позволяют создавать ветки, делать коммиты и разрешать конфликты слияния.
- Из редактора можно запустить один метод `unittest` или весь каталог `tests/`. Дерево результатов ведёт к строке упавшей проверки.
- Рефакторинг Rename обновляет ссылки на переименованную функцию, а Extract Function выносит повторяющийся код в отдельную функцию.
- Встроенные инспекции проверяют стиль PEP 8 и соответствие параметров в docstrings сигнатурам функций.
- В настройках проекта можно выбрать интерпретатор Python, создать виртуальное окружение и установить в него Sphinx.

[Сравнение с C++ и Unity и примеры работы в PyCharm](docs/STACK_COMPARISON.md)

## Документация

[Готовый HTML-справочник](docs/build/html/index.html) входит в репозиторий.
Ссылка «исходный код» у функции ведёт к её определению. Для `config`
код приведён под описанием настроек.

**Только для пересборки** установите зависимости из
[requirements-docs.txt](requirements-docs.txt) и запустите Sphinx из корня проекта.
В Linux и macOS замените `python` на `python3`.

```sh
python -m pip install -r requirements-docs.txt
sphinx-build -W -b html docs/sphinx docs/build/html
```

Если `sphinx-build` отсутствует в PATH, используйте
`python -m sphinx -W -b html docs/sphinx docs/build/html`.

- [Как устроен проект — простое объяснение к защите (HOW_IT_WORKS.md)](HOW_IT_WORKS.md) — устройство 7 модулей, 4 карт, алгоритмов BFS / Дейкстры / A*, игры и тестов простыми словами.
- [Техническое руководство разработчика (DOCS.md)](DOCS.md) — архитектура модулей, контракты API, формат карт, математическая модель A\* и tie-breaking `h * 1.001`.
- [Спецификация (SPEC.md)](SPEC.md), [План работ (PLAN.md)](PLAN.md), [Журнал прогресса (PROGRESS.md)](PROGRESS.md), [Сравнение стеков (docs/STACK_COMPARISON.md)](docs/STACK_COMPARISON.md).
- [HTML-справочник API (`docs/api/`)](docs/api/algorithms.html) — автогенерируемая документация по исходному коду на базе встроенного `pydoc`.
- Конфигурация портала документации: [mkdocs.yml](mkdocs.yml).

Пересборка HTML-документации `pydoc` одной командой (без сторонних зависимостей):

```bash
python docs/generate_docs.py
```

Предпросмотр через MkDocs (при наличии установленного `mkdocs`):

```bash
mkdocs serve
```


