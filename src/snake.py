"""Terminal Snake game using only the Python standard library."""
from __future__ import annotations

import os
import random
import sys
import time
from contextlib import contextmanager
from typing import Iterable

WIDTH = 24
HEIGHT = 14
TICK_SECONDS = 0.16
FOOD_COUNT = 3
DIRECTIONS = {
    "w": (0, -1), "up": (0, -1),
    "s": (0, 1), "down": (0, 1),
    "a": (-1, 0), "left": (-1, 0),
    "d": (1, 0), "right": (1, 0),
}


def initial_snake(width: int = WIDTH, height: int = HEIGHT) -> list[tuple[int, int]]:
    """Return a short horizontal snake near the center of the board."""
    x, y = width // 2, height // 2
    return [(x, y), (x - 1, y), (x - 2, y)]


def place_food_items(snake: Iterable[tuple[int, int]], count: int = FOOD_COUNT,
                     width: int = WIDTH, height: int = HEIGHT,
                     rng=random, existing: Iterable[tuple[int, int]] = ()) -> set[tuple[int, int]]:
    """Place several food items on distinct, unoccupied random cells."""
    occupied = set(snake) | set(existing)
    free = [(x, y) for y in range(height) for x in range(width)
            if (x, y) not in occupied]
    return set(rng.sample(free, k=min(count, len(free))))


def place_food(snake: Iterable[tuple[int, int]], width: int = WIDTH,
               height: int = HEIGHT, rng=random) -> tuple[int, int] | None:
    """Return one random free cell (kept as a small helper for callers)."""
    items = place_food_items(snake, 1, width, height, rng)
    return next(iter(items), None)


def _food_set(food) -> set[tuple[int, int]]:
    """Accept one coordinate or a collection of food coordinates."""
    if food is None:
        return set()
    if isinstance(food, tuple) and len(food) == 2 and all(isinstance(v, int) for v in food):
        return {food}
    return set(food)


def advance_snake(snake: list[tuple[int, int]], direction: tuple[int, int],
                  food, width: int = WIDTH,
                  height: int = HEIGHT) -> tuple[list[tuple[int, int]], bool, bool]:
    """Move once; return (new_snake, ate_food, collision)."""
    head_x, head_y = snake[0]
    dx, dy = direction
    new_head = (head_x + dx, head_y + dy)
    ate = new_head in _food_set(food)
    body_to_check = snake if ate else snake[:-1]
    collision = (
        new_head[0] < 0 or new_head[0] >= width
        or new_head[1] < 0 or new_head[1] >= height
        or new_head in body_to_check
    )
    if collision:
        return snake[:], False, True
    moved = [new_head, *snake]
    if not ate:
        moved.pop()
    return moved, ate, False


def opposite(first: tuple[int, int], second: tuple[int, int]) -> bool:
    return first[0] == -second[0] and first[1] == -second[1]


def render(snake: list[tuple[int, int]], food, score: int,
           width: int = WIDTH, height: int = HEIGHT) -> str:
    cells = [[" " for _ in range(width)] for _ in range(height)]
    for fx, fy in _food_set(food):
        cells[fy][fx] = "*"
    for index, (x, y) in enumerate(snake):
        cells[y][x] = "@" if index == 0 else "o"
    border = "+" + "-" * width + "+"
    rows = [border]
    rows.extend("|" + "".join(row) + "|" for row in cells)
    rows.append(border)
    rows.append(f"Score: {score}   Controls: W/A/S/D or arrow keys   R: restart   Q: quit")
    return "\n".join(rows)


@contextmanager
def keyboard_mode():
    """Enable single-key input on supported interactive terminals."""
    if os.name == "nt":
        yield
        return
    import termios
    import tty

    if not sys.stdin.isatty():
        raise RuntimeError("Run this game in an interactive terminal.")
    old_settings = termios.tcgetattr(sys.stdin)
    try:
        tty.setcbreak(sys.stdin.fileno())
        yield
    finally:
        termios.tcsetattr(sys.stdin, termios.TCSADRAIN, old_settings)


def read_key() -> str | None:
    """Read one key without waiting; supports arrows and WASD."""
    if os.name == "nt":
        import msvcrt
        if not msvcrt.kbhit():
            return None
        key = msvcrt.getch()
        if key in (b"\x00", b"\xe0"):
            code = msvcrt.getch()
            return {b"H": "up", b"P": "down", b"K": "left", b"M": "right"}.get(code)
        try:
            return key.decode("utf-8").lower()
        except UnicodeDecodeError:
            return None

    import select
    if not select.select([sys.stdin], [], [], 0)[0]:
        return None
    key = sys.stdin.read(1)
    if key != "\x1b":
        return key.lower()
    if select.select([sys.stdin], [], [], 0.01)[0]:
        sys.stdin.read(1)
        if select.select([sys.stdin], [], [], 0.01)[0]:
            code = sys.stdin.read(1)
            return {"A": "up", "B": "down", "D": "left", "C": "right"}.get(code)
    return None


def play() -> None:
    snake = initial_snake()
    direction = (1, 0)
    foods = place_food_items(snake)
    score = 0
    tick = TICK_SECONDS
    print("\033[?25l", end="")
    try:
        with keyboard_mode():
            while True:
                print("\033[H\033[2J" + render(snake, foods, score), flush=True)
                key = read_key()
                if key == "q":
                    break
                if key == "r":
                    snake = initial_snake()
                    direction = (1, 0)
                    foods = place_food_items(snake)
                    score = 0
                    tick = TICK_SECONDS
                    continue
                candidate = DIRECTIONS.get(key)
                if candidate and not opposite(candidate, direction):
                    direction = candidate

                snake, ate, hit = advance_snake(snake, direction, foods)
                if hit:
                    print("\nGame over! Final score:", score)
                    print("Press R to restart or Q to quit.")
                    while True:
                        key = read_key()
                        if key == "q":
                            return
                        if key == "r":
                            snake = initial_snake()
                            direction = (1, 0)
                            foods = place_food_items(snake)
                            score = 0
                            tick = TICK_SECONDS
                            break
                        time.sleep(0.05)
                    continue
                if ate:
                    score += 10
                    foods.discard(snake[0])
                    foods.update(place_food_items(snake, FOOD_COUNT - len(foods), existing=foods))
                    tick = max(0.07, TICK_SECONDS - (score // 50) * 0.01)
                    if not foods:
                        print("\nYou win! Final score:", score)
                        return
                time.sleep(tick)
    finally:
        print("\033[?25h", end="\n", flush=True)


def main() -> None:
    try:
        play()
    except (RuntimeError, KeyboardInterrupt) as exc:
        if isinstance(exc, RuntimeError):
            print(exc, file=sys.stderr)
        else:
            print("\nGame stopped.", file=sys.stderr)


if __name__ == "__main__":
    main()
