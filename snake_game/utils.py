import random


def random_food(height, width, snake_set):
    while True:
        pos = (random.randint(1, height - 2), random.randint(1, width - 2))
        if pos not in snake_set:
            return pos
