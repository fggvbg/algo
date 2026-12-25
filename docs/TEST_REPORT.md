# Результаты unittest

Для каждой из 18 функций выделен файл `tests/test_<имя_функции>.py`.
Внутри него каждый метод проверяет один сценарий этой функции.
В `config.py` функций нет. Отдельный файл `tests/test_config.py` проверяет
константы и доступность звука. Всего в 19 файлах 101 тест.

## Полный прогон

```text
python -m unittest discover -s tests -v
Ran 101 tests

OK
```

[Готовая документация Sphinx](build/html/index.html) · [Инструкция по пересборке](../README.md#документация)

## Соответствие функций и файлов

| Модуль | Функция | Файл тестов | Сценариев |
|---|---|---|---:|
| `main.py` | `parse_args()` | [`tests/test_parse_args.py`](../tests/test_parse_args.py) | 3 |
| `main.py` | `main()` | [`tests/test_main.py`](../tests/test_main.py) | 3 |
| `maps.py` | `build_map()` | [`tests/test_build_map.py`](../tests/test_build_map.py) | 12 |
| `maps.py` | `is_walkable()` | [`tests/test_is_walkable.py`](../tests/test_is_walkable.py) | 6 |
| `maps.py` | `get_neighbors()` | [`tests/test_get_neighbors.py`](../tests/test_get_neighbors.py) | 2 |
| `algorithms.py` | `reconstruct()` | [`tests/test_reconstruct.py`](../tests/test_reconstruct.py) | 2 |
| `algorithms.py` | `astar()` | [`tests/test_astar.py`](../tests/test_astar.py) | 7 |
| `algorithms.py` | `dijkstra()` | [`tests/test_dijkstra.py`](../tests/test_dijkstra.py) | 7 |
| `algorithms.py` | `bfs()` | [`tests/test_bfs.py`](../tests/test_bfs.py) | 8 |
| `benchmark.py` | `collect_benchmark_stats()` | [`tests/test_collect_benchmark_stats.py`](../tests/test_collect_benchmark_stats.py) | 8 |
| `benchmark.py` | `run_benchmark()` | [`tests/test_run_benchmark.py`](../tests/test_run_benchmark.py) | 4 |
| `io_handler.py` | `init_console()` | [`tests/test_init_console.py`](../tests/test_init_console.py) | 1 |
| `io_handler.py` | `keyboard_mode()` | [`tests/test_keyboard_mode.py`](../tests/test_keyboard_mode.py) | 3 |
| `io_handler.py` | `clear_screen()` | [`tests/test_clear_screen.py`](../tests/test_clear_screen.py) | 2 |
| `io_handler.py` | `play_beep()` | [`tests/test_play_beep.py`](../tests/test_play_beep.py) | 2 |
| `io_handler.py` | `poll_key()` | [`tests/test_poll_key.py`](../tests/test_poll_key.py) | 5 |
| `io_handler.py` | `render_frame()` | [`tests/test_render_frame.py`](../tests/test_render_frame.py) | 2 |
| `game.py` | `play_game()` | [`tests/test_play_game.py`](../tests/test_play_game.py) | 14 |
| `config.py` | Константы и инициализация | [`tests/test_config.py`](../tests/test_config.py) | 10 |

## Методы из вывода unittest

### [`tests/test_parse_args.py`](../tests/test_parse_args.py) (3)

```text
test_parse_args_benchmark_only
test_parse_args_default
test_parse_args_play_only
```

### [`tests/test_main.py`](../tests/test_main.py) (3)

```text
test_main_benchmark_only
test_main_default
test_main_play_only
```

### [`tests/test_build_map.py`](../tests/test_build_map.py) (12)

```text
test_build_map_1_deterministic
test_build_map_1_layout
test_build_map_2_deterministic
test_build_map_2_layout
test_build_map_3_deterministic
test_build_map_3_layout
test_build_map_4_deterministic
test_build_map_4_layout
test_build_map_rejects_above_range
test_build_map_rejects_boolean
test_build_map_rejects_negative
test_build_map_rejects_zero
```

### [`tests/test_is_walkable.py`](../tests/test_is_walkable.py) (6)

```text
test_is_walkable_above_grid
test_is_walkable_below_grid
test_is_walkable_left_edge_outside
test_is_walkable_open
test_is_walkable_right_edge_outside
test_is_walkable_wall
```

### [`tests/test_get_neighbors.py`](../tests/test_get_neighbors.py) (2)

```text
test_get_neighbors_corner
test_get_neighbors_excludes_walls
```

### [`tests/test_reconstruct.py`](../tests/test_reconstruct.py) (2)

```text
test_reconstruct_parent_chain
test_reconstruct_single_node
```

### [`tests/test_astar.py`](../tests/test_astar.py) (7)

```text
test_astar_blocked_goal
test_astar_blocked_start
test_astar_map_1_shortest_path
test_astar_map_2_shortest_path
test_astar_map_3_unreachable
test_astar_map_4_shortest_path
test_astar_same_start_goal
```

### [`tests/test_dijkstra.py`](../tests/test_dijkstra.py) (7)

```text
test_dijkstra_blocked_goal
test_dijkstra_blocked_start
test_dijkstra_map_1_shortest_path
test_dijkstra_map_2_shortest_path
test_dijkstra_map_3_unreachable
test_dijkstra_map_4_shortest_path
test_dijkstra_same_start_goal
```

### [`tests/test_bfs.py`](../tests/test_bfs.py) (8)

```text
test_bfs_blocked_goal
test_bfs_blocked_start
test_bfs_excludes_pending_neighbors
test_bfs_map_1_shortest_path
test_bfs_map_2_shortest_path
test_bfs_map_3_unreachable
test_bfs_map_4_shortest_path
test_bfs_same_start_goal
```

### [`tests/test_collect_benchmark_stats.py`](../tests/test_collect_benchmark_stats.py) (8)

```text
test_collect_benchmark_stats_all_maps
test_collect_benchmark_stats_map1_entries
test_collect_benchmark_stats_map2_entries
test_collect_benchmark_stats_map3_entries
test_collect_benchmark_stats_map4_average
test_collect_benchmark_stats_map4_entries
test_collect_benchmark_stats_map4_node_reduction
test_collect_benchmark_stats_map4_path_length
```

### [`tests/test_run_benchmark.py`](../tests/test_run_benchmark.py) (4)

```text
test_run_benchmark_node_reduction
test_run_benchmark_table_header
test_run_benchmark_wait_for_enter
test_run_benchmark_without_prompt
```

### [`tests/test_init_console.py`](../tests/test_init_console.py) (1)

```text
test_init_console_enables_ansi
```

### [`tests/test_keyboard_mode.py`](../tests/test_keyboard_mode.py) (3)

```text
test_keyboard_mode_posix_restores_after_interrupt
test_keyboard_mode_posix_restores_settings
test_keyboard_mode_windows_skips_terminal_setup
```

### [`tests/test_clear_screen.py`](../tests/test_clear_screen.py) (2)

```text
test_clear_screen_posix
test_clear_screen_windows
```

### [`tests/test_play_beep.py`](../tests/test_play_beep.py) (2)

```text
test_play_beep_disabled
test_play_beep_enabled
```

### [`tests/test_poll_key.py`](../tests/test_poll_key.py) (5)

```text
test_poll_key_command
test_poll_key_idle
test_poll_key_no_msvcrt
test_poll_key_right_arrow
test_poll_key_uppercase_wasd
```

### [`tests/test_render_frame.py`](../tests/test_render_frame.py) (2)

```text
test_render_frame_active_path
test_render_frame_collision
```

### [`tests/test_play_game.py`](../tests/test_play_game.py) (14)

```text
test_play_game_collision_stops_search
test_play_game_move_into_wall
test_play_game_move_right
test_play_game_no_path_on_timer
test_play_game_open_benchmark
test_play_game_place_wall
test_play_game_protect_border
test_play_game_protect_wolf_cell
test_play_game_quit
test_play_game_remove_wall
test_play_game_restart_resets_direction
test_play_game_select_map
test_play_game_wolf_catches_cow_on_timer
test_play_game_wolf_waits_before_deadline
```

### [`tests/test_config.py`](../tests/test_config.py) (10)

```text
test_arrows_scan_codes
test_beep_duration_positive
test_beep_frequency_positive
test_benchmark_repeats_map4_default
test_dirs_wasd
test_frame_delay_positive
test_has_sound_with_winsound
test_has_sound_without_winsound
test_map_names_ids
test_wolf_interval_positive
```
