# Exercise 5: Number guessing game

## Difficulty settings

| Level | Number range | Guess chances |
|---|---:|---:|
| Easy | 1 to 20 | 7 |
| Medium | 1 to 50 | 6 |
| Hard | 1 to 100 | 5 |

After each incorrect guess, the game tells the player whether the hidden number is higher or lower and displays the remaining chances. It ends on a correct guess or when all chances are used, reveals the number after a loss, and offers a new round.

## Requirements
Python 3.10 or newer. No third-party package is required.

## Run
From the repository root:

```bash
python src/number_guessing.py
```

Choose a difficulty, enter guesses within the displayed range, and answer y/n to play again.

## Tests
```bash
PYTHONPATH=src python -m unittest discover -s tests -p 'test_exercise_05_number_guessing.py' -v
```
