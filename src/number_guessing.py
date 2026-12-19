"""Terminal number-guessing game with difficulty levels and replay support."""
import random

DIFFICULTIES = {
    "1": ("Asan", 1, 50, 10),
    "2": ("Motavaset", 1, 100, 8),
    "3": ("Sakht", 1, 200, 7),
}


def difficulty_settings(choice):
    """Return (label, lower_bound, upper_bound, attempts) for a level."""
    if choice not in DIFFICULTIES:
        raise ValueError("Sath-e doshvary namotabar ast.")
    return DIFFICULTIES[choice]


def evaluate_guess(secret, guess):
    """Return 'correct', 'low', or 'high'."""
    if guess == secret:
        return "correct"
    return "low" if guess < secret else "high"


def play_round(input_fn=input, print_fn=print, randint_fn=random.randint):
    """Play one round; return True if the player guessed correctly."""
    print_fn("\nSath-e doshvary ra entekhab kon:")
    for key, (label, low, high, attempts) in DIFFICULTIES.items():
        print_fn(f"{key}) {label} — adad beyn {low} ta {high} | {attempts} forsat")
    while True:
        choice = input_fn("Entekhab (1, 2 ya 3): ").strip()
        if choice in DIFFICULTIES:
            break
        print_fn("Entekhab namotabar ast; yeki az gozinehaye 1, 2 ya 3 ra vared kon.")

    label, lower, upper, max_attempts = difficulty_settings(choice)
    secret = randint_fn(lower, upper)
    print_fn(f"Yek adad beyn-e {lower} va {upper} entekhab shode ast. Sath: {label}")

    for attempt in range(1, max_attempts + 1):
        while True:
            raw = input_fn(f"hads {attempt} az {max_attempts}: ").strip()
            try:
                guess = int(raw)
            except ValueError:
                print_fn("Lotfan yek adad-e sahih vared kon.")
                continue
            if lower <= guess <= upper:
                break
            print_fn(f"Adad bayad beyn-e {lower} va {upper} bashad.")

        result = evaluate_guess(secret, guess)
        if result == "correct":
            print_fn(f"Afarin! Adad dorost bood. Tedad-e hads-ha: {attempt}")
            return True
        print_fn("Adad-e makhfi bozorgtar ast." if result == "low" else "Adad-e makhfi koochaktar ast.")

    print_fn(f"Forsatha tamam shod. Adad-e dorost {secret} bood.")
    return False


def main():
    print_fn = print
    print_fn("=== Bazi-ye hads-e adad ===")
    while True:
        play_round()
        answer = input("Dobare bazi mikoni? (bale/kheyr): ").strip().casefold()
        if answer not in {"bale", "b", "yes", "y"}:
            print("Khoda negahdar!")
            break


if __name__ == "__main__":
    main()
