"""Exercise 1: generate 100 random integers and calculate sliding averages.

Each result is the arithmetic mean of three consecutive values. Therefore,
100 input values produce 98 overlapping windows:
[0:3], [1:4], ..., [97:100].
"""
from __future__ import annotations

import random
from collections.abc import Sequence

ARRAY_SIZE = 100
MIN_VALUE = 1
MAX_VALUE = 100
WINDOW_SIZE = 3


def calculate_sliding_averages(values: Sequence[int]) -> list[float]:
    """Return the mean of every group of three consecutive values."""
    if len(values) < WINDOW_SIZE:
        raise ValueError("آرایه باید حداقل سه عنصر داشته باشد.")

    return [
        sum(values[start : start + WINDOW_SIZE]) / WINDOW_SIZE
        for start in range(len(values) - WINDOW_SIZE + 1)
    ]


def generate_random_array(
    size: int = ARRAY_SIZE,
    minimum: int = MIN_VALUE,
    maximum: int = MAX_VALUE,
    *,
    rng: random.Random | None = None,
) -> list[int]:
    """Create an array of random integers in the inclusive range."""
    if size < 0:
        raise ValueError("تعداد عناصر نمی‌تواند منفی باشد.")
    if minimum > maximum:
        raise ValueError("حداقل مقدار نباید از حداکثر مقدار بیشتر باشد.")

    generator = rng if rng is not None else random
    return [generator.randint(minimum, maximum) for _ in range(size)]


def print_results(original: Sequence[int], averages: Sequence[float]) -> None:
    """Display the source array, every sliding window, and its mean."""
    print("\nآرایهٔ اول (۱۰۰ عدد صحیح تصادفی):")
    print(original)

    print("\nآرایهٔ دوم (میانگین پنجره‌های سه‌تایی متوالی):")
    print([round(value, 2) for value in averages])

    print("\nجزئیات محاسبات:")
    for index, average in enumerate(averages):
        group = original[index : index + WINDOW_SIZE]
        print(
            f"خانه‌های {index + 1} تا {index + WINDOW_SIZE}: "
            f"{group} -> میانگین = {sum(group)} / 3 = {average:.2f}"
        )

    print(f"\nتعداد عناصر آرایهٔ اول: {len(original)}")
    print(f"تعداد میانگین‌های آرایهٔ دوم: {len(averages)}")


def main() -> None:
    original = generate_random_array()
    averages = calculate_sliding_averages(original)
    print_results(original, averages)


if __name__ == "__main__":
    main()
