# Exercise 3: Terminal Snake game

The game runs in an interactive terminal and uses only the Python standard library.

## Features
- Move with W/A/S/D or the arrow keys.
- Three randomly positioned food items appear on the board; collected food is replaced while space remains.
- Eating food increases the snake's length and score.
- Game speed increases as the score rises.
- Hitting a wall or the snake's body ends the round.
- Press R to restart and Q to quit.

## Requirements and run
Python 3.10 or newer. Run from the repository root:

```bash
python src/snake.py
```

Use a real interactive terminal (for example Windows Terminal or the VS Code terminal).

## Tests
```bash
PYTHONPATH=src python -m unittest discover -s tests -p 'test_exercise_03_snake.py' -v
```
