import curses

from snake_game.game import run_game


def main():
    curses.wrapper(run_game)
