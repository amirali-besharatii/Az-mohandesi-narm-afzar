"""Terminal number-guessing game matching the three required difficulty levels."""
import random

DIFFICULTIES = {
    "1": ("Easy", 1, 20, 7),
    "2": ("Medium", 1, 50, 6),
    "3": ("Hard", 1, 100, 5),
}


def difficulty_settings(choice):
    """Return (label, lower_bound, upper_bound, attempts) for a level."""
    if choice not in DIFFICULTIES:
        raise ValueError("Invalid difficulty level.")
    return DIFFICULTIES[choice]


def evaluate_guess(secret, guess):
    """Return 'correct', 'low', or 'high'."""
    if guess == secret:
        return "correct"
    return "low" if guess < secret else "high"


def play_round(input_fn=input, print_fn=print, randint_fn=random.randint):
    """Play one round; return True if the player guessed correctly."""
    print_fn("\\nChoose difficulty:")
    for key, (label, low, high, attempts) in DIFFICULTIES.items():
        print_fn(f"{key}) {label}: numbers {low}-{high}, {attempts} attempts")
    while True:
        choice = input_fn("Select level (1, 2, or 3): ").strip()
        if choice in DIFFICULTIES:
            break
        print_fn("Invalid choice. Enter 1, 2, or 3.")

    label, lower, upper, max_attempts = difficulty_settings(choice)
    secret = randint_fn(lower, upper)
    print_fn(f"Guess a number from {lower} to {upper}. Level: {label}")

    for attempt in range(1, max_attempts + 1):
        while True:
            raw = input_fn(f"Guess {attempt} of {max_attempts}: ").strip()
            try:
                guess = int(raw)
            except ValueError:
                print_fn("Please enter a whole number.")
                continue
            if lower <= guess <= upper:
                break
            print_fn(f"Your guess must be between {lower} and {upper}.")

        result = evaluate_guess(secret, guess)
        if result == "correct":
            print_fn(f"Correct! You guessed it in {attempt} attempt(s).")
            return True

        print_fn("The hidden number is higher." if result == "low" else "The hidden number is lower.")
        remaining = max_attempts - attempt
        print_fn(f"Remaining chances: {remaining}")

    print_fn(f"No chances left. The correct number was {secret}.")
    return False


def main():
    print("=== Number Guessing Game ===")
    while True:
        play_round()
        answer = input("Play again? (y/n): ").strip().casefold()
        if answer not in {"y", "yes"}:
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()
