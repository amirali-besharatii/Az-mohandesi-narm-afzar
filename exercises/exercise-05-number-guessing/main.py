"""Terminal number-guessing game with difficulty levels and replay support."""
import random

DIFFICULTIES = {
    "1": ("آسان", 1, 50, 10),
    "2": ("متوسط", 1, 100, 8),
    "3": ("سخت", 1, 200, 7),
}


def difficulty_settings(choice):
    """Return (label, lower_bound, upper_bound, attempts) for a level."""
    if choice not in DIFFICULTIES:
        raise ValueError("سطح دشواری نامعتبر است.")
    return DIFFICULTIES[choice]


def evaluate_guess(secret, guess):
    """Return 'correct', 'low', or 'high'."""
    if guess == secret:
        return "correct"
    return "low" if guess < secret else "high"


def play_round(input_fn=input, print_fn=print, randint_fn=random.randint):
    """Play one round; return True if the player guessed correctly."""
    print_fn("\nسطح دشواری را انتخاب کن:")
    for key, (label, low, high, attempts) in DIFFICULTIES.items():
        print_fn(f"{key}) {label} — عددی بین {low} تا {high}، {attempts} فرصت")
    while True:
        choice = input_fn("انتخاب (۱، ۲ یا ۳): ").strip()
        # Accept Persian and Arabic numerals as well as English digits.
        choice = choice.translate(str.maketrans("۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩", "01234567890123456789"))
        if choice in DIFFICULTIES:
            break
        print_fn("انتخاب نامعتبر است؛ یکی از گزینه‌های ۱، ۲ یا ۳ را وارد کن.")

    label, lower, upper, max_attempts = difficulty_settings(choice)
    secret = randint_fn(lower, upper)
    print_fn(f"یک عدد بین {lower} و {upper} انتخاب شده است. سطح: {label}")

    for attempt in range(1, max_attempts + 1):
        while True:
            raw = input_fn(f"حدس {attempt} از {max_attempts}: ").strip()
            try:
                guess = int(raw.translate(str.maketrans("۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩", "01234567890123456789")))
            except ValueError:
                print_fn("لطفاً یک عدد صحیح وارد کن.")
                continue
            if lower <= guess <= upper:
                break
            print_fn(f"عدد باید بین {lower} و {upper} باشد.")

        result = evaluate_guess(secret, guess)
        if result == "correct":
            print_fn(f"آفرین! عدد درست بود. تعداد حدس‌ها: {attempt}")
            return True
        print_fn("عدد مخفی بزرگ‌تر است." if result == "low" else "عدد مخفی کوچک‌تر است.")

    print_fn(f"فرصت‌ها تمام شد. عدد درست {secret} بود.")
    return False


def main():
    print_fn = print
    print_fn("=== بازی حدس عدد ===")
    while True:
        play_round()
        answer = input("دوباره بازی می‌کنی؟ (بله/خیر): ").strip().casefold()
        if answer not in {"بله", "ب", "yes", "y"}:
            print("خدانگهدار!")
            break


if __name__ == "__main__":
    main()
