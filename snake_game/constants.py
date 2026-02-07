UP = (-1, 0)
DOWN = (1, 0)
LEFT = (0, -1)
RIGHT = (0, 1)

KEY_TO_DIR = {
    ord("h"): LEFT,
    ord("j"): DOWN,
    ord("k"): UP,
    ord("l"): RIGHT,
}

OPPOSITE = {
    UP: DOWN,
    DOWN: UP,
    LEFT: RIGHT,
    RIGHT: LEFT,
}

VERTICAL_DELAY_MULTIPLIER = 1.45

MIN_HEIGHT = 10
MIN_WIDTH = 20
MAX_HEIGHT = 20
MAX_WIDTH = 40

MIN_TERM_HEIGHT = 12
MIN_TERM_WIDTH = 22
