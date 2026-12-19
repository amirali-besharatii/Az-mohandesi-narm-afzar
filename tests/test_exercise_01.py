"""Unit tests for exercise 1."""
from __future__ import annotations

import importlib.util
import random
import unittest
from pathlib import Path

MODULE_PATH = (
    Path(__file__).resolve().parents[1]
    / "exercises"
    / "exercise-01-array-processing"
    / "main.py"
)
SPEC = importlib.util.spec_from_file_location("exercise_01", MODULE_PATH)
assert SPEC is not None and SPEC.loader is not None
exercise = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(exercise)


class SlidingAverageTests(unittest.TestCase):
    def test_overlapping_windows(self) -> None:
        self.assertEqual(
            exercise.calculate_sliding_averages([1, 2, 3, 4]),
            [2.0, 3.0],
        )

    def test_exactly_three_values(self) -> None:
        self.assertEqual(
            exercise.calculate_sliding_averages([3, 6, 9]),
            [6.0],
        )

    def test_100_values_produce_98_averages(self) -> None:
        values = list(range(100))
        result = exercise.calculate_sliding_averages(values)
        self.assertEqual(len(result), 98)
        self.assertEqual(result[0], 1.0)
        self.assertEqual(result[-1], 97.0)

    def test_too_few_values_raise_error(self) -> None:
        with self.assertRaises(ValueError):
            exercise.calculate_sliding_averages([1, 2])

    def test_random_array_size_and_range(self) -> None:
        values = exercise.generate_random_array(
            100, 1, 10, rng=random.Random(7)
        )
        self.assertEqual(len(values), 100)
        self.assertTrue(all(1 <= value <= 10 for value in values))

    def test_invalid_random_array_arguments(self) -> None:
        with self.assertRaises(ValueError):
            exercise.generate_random_array(-1)
        with self.assertRaises(ValueError):
            exercise.generate_random_array(5, 10, 1)


if __name__ == "__main__":
    unittest.main()
