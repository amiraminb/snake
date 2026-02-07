import curses
import time

from snake_game.constants import (
    DOWN,
    KEY_TO_DIR,
    MAX_HEIGHT,
    MAX_WIDTH,
    MIN_HEIGHT,
    MIN_TERM_HEIGHT,
    MIN_TERM_WIDTH,
    MIN_WIDTH,
    OPPOSITE,
    RIGHT,
    UP,
    VERTICAL_DELAY_MULTIPLIER,
)
from snake_game.render import draw_frame, draw_game_over, draw_paused
from snake_game.utils import random_food


def _init_colors():
    curses.start_color()
    curses.use_default_colors()
    curses.init_pair(1, curses.COLOR_GREEN, -1)
    curses.init_pair(2, curses.COLOR_RED, -1)
    curses.init_pair(3, curses.COLOR_CYAN, -1)
    return {
        "snake": curses.color_pair(1),
        "food": curses.color_pair(2) | curses.A_BOLD,
        "score": curses.color_pair(3),
    }


def _create_window(stdscr):
    sh, sw = stdscr.getmaxyx()
    height = max(MIN_HEIGHT, min(sh - 2, MAX_HEIGHT))
    width = max(MIN_WIDTH, min(sw - 2, MAX_WIDTH))

    if sh < MIN_TERM_HEIGHT or sw < MIN_TERM_WIDTH:
        stdscr.clear()
        stdscr.addstr(
            0,
            0,
            f"Terminal too small. Resize to at least {MIN_TERM_WIDTH}x{MIN_TERM_HEIGHT}.",
        )
        stdscr.addstr(2, 0, "Press any key to exit.")
        stdscr.nodelay(False)
        stdscr.getch()
        return None, None, None

    top = (sh - height) // 2
    left = (sw - width) // 2
    win = curses.newwin(height, width, top, left)
    win.nodelay(True)
    win.keypad(True)
    return win, height, width


def _tick_delay(score, direction):
    base_delay = 0.12 * (0.94 ** min(score, 25))
    base_delay = max(0.045, base_delay)
    if direction in (UP, DOWN):
        return base_delay * VERTICAL_DELAY_MULTIPLIER
    return base_delay


def run_game(stdscr):
    curses.curs_set(0)
    stdscr.nodelay(True)
    stdscr.keypad(True)

    colors = _init_colors()
    win, height, width = _create_window(stdscr)
    if win is None:
        return
    assert height is not None
    assert width is not None

    center_y = height // 2
    center_x = width // 2
    snake = [
        (center_y, center_x - 1),
        (center_y, center_x),
        (center_y, center_x + 1),
    ]
    snake_set = set(snake)
    direction = RIGHT

    food = random_food(height, width, snake_set)
    score = 0
    paused = False
    last_tick = time.monotonic()

    while True:
        key = win.getch()
        if key != -1:
            if key in KEY_TO_DIR:
                new_dir = KEY_TO_DIR[key]
                if new_dir != OPPOSITE[direction]:
                    direction = new_dir
            elif key in (ord("q"), 27):
                return
            elif key == ord("p"):
                paused = not paused

        if paused:
            draw_paused(win, height, width, score, colors["score"])
            time.sleep(0.01)
            continue

        now = time.monotonic()
        if now - last_tick < _tick_delay(score, direction):
            time.sleep(0.001)
            continue
        last_tick = now

        head_y, head_x = snake[-1]
        dy, dx = direction
        new_head = (head_y + dy, head_x + dx)

        hit_wall = (
            new_head[0] <= 0
            or new_head[0] >= height - 1
            or new_head[1] <= 0
            or new_head[1] >= width - 1
        )
        if hit_wall or new_head in snake_set:
            break

        snake.append(new_head)
        snake_set.add(new_head)

        if new_head == food:
            score += 1
            food = random_food(height, width, snake_set)
        else:
            tail = snake.pop(0)
            snake_set.remove(tail)

        draw_frame(
            win,
            height,
            width,
            score,
            colors["score"],
            food,
            colors["food"],
            snake,
            colors["snake"],
        )

    draw_game_over(win, height, width, score)
    while True:
        key = win.getch()
        if key in (ord("q"), 27):
            return
        if key == ord("r"):
            run_game(stdscr)
            return
