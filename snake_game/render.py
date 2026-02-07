import curses


def draw_border(win):
    win.border()


def draw_paused(win, height, width, score, score_color):
    win.clear()
    draw_border(win)
    win.addstr(0, 2, f" score: {score} ", score_color)
    win.addstr(height // 2, max(2, (width - 18) // 2), "Paused (p to resume)")
    win.refresh()


def draw_frame(win, height, width, score, score_color, food, food_color, snake, snake_color):
    win.clear()
    draw_border(win)
    win.addstr(0, 2, f" score: {score} ", score_color)
    win.addstr(food[0], food[1], "*", food_color)

    for y, x in snake[:-1]:
        win.addstr(y, x, "o", snake_color)
    hy, hx = snake[-1]
    win.addstr(hy, hx, "@", snake_color | curses.A_BOLD)
    win.refresh()


def draw_game_over(win, height, width, score):
    win.nodelay(False)
    win.clear()
    draw_border(win)
    win.addstr(height // 2 - 1, max(2, (width - 9) // 2), "Game Over", curses.A_BOLD)
    win.addstr(height // 2, max(2, (width - 20) // 2), f"Final score: {score}")
    win.addstr(height // 2 + 2, max(2, (width - 25) // 2), "Press r to restart, q to quit")
    win.refresh()
