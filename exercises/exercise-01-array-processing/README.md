# Exercise 1: Array processing

The program creates an array of 100 random integers (1 to 100), then calculates the average of every three consecutive, overlapping values. The second array contains 98 averages.

## Requirements
Python 3.10 or newer. No third-party package is required.

## Run
From the repository root:

```bash
python src/array_processing.py
```

The program prints the original array, the averages array, and the details of each three-value calculation.

## Tests
```bash
PYTHONPATH=src python -m unittest discover -s tests -p 'test_exercise_01.py' -v
```
