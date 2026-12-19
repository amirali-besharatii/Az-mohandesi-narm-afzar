"""Password strength checker and secure password generator."""
from __future__ import annotations

import getpass
import secrets
import string

MIN_RECOMMENDED_LENGTH = 12
COMMON_PASSWORDS = {
    "password", "password123", "123456789", "qwerty123",
    "admin123", "letmein", "welcome123",
}
CHARACTER_GROUPS = (
    string.ascii_lowercase,
    string.ascii_uppercase,
    string.digits,
    "!@#$%^&*()-_=+[]{};:,.?/".replace(" ", ""),
)


def check_password(password: str) -> dict:
    """Return a strength report without retaining or printing the password."""
    checks = {
        "at_least_12_characters": len(password) >= MIN_RECOMMENDED_LENGTH,
        "lowercase": any(char in string.ascii_lowercase for char in password),
        "uppercase": any(char in string.ascii_uppercase for char in password),
        "digit": any(char in string.digits for char in password),
        "special_character": any(char in CHARACTER_GROUPS[3] for char in password),
    }
    common = password.casefold() in COMMON_PASSWORDS
    score = sum(checks.values())
    if common:
        label = "very weak"
    elif score <= 2:
        label = "weak"
    elif score <= 3:
        label = "moderate"
    elif score == 4:
        label = "strong"
    else:
        label = "very strong"
    suggestions = [name for name, passed in checks.items() if not passed]
    if common:
        suggestions.append("avoid_common_passwords")
    return {
        "score": score,
        "maximum_score": len(checks),
        "label": label,
        "checks": checks,
        "is_common": common,
        "suggestions": suggestions,
    }


def generate_password(length: int = 16, use_lower: bool = True,
                      use_upper: bool = True, use_digits: bool = True,
                      use_special: bool = True) -> str:
    """Generate a password using the operating system's secure random source."""
    selected = []
    if use_lower:
        selected.append(CHARACTER_GROUPS[0])
    if use_upper:
        selected.append(CHARACTER_GROUPS[1])
    if use_digits:
        selected.append(CHARACTER_GROUPS[2])
    if use_special:
        selected.append(CHARACTER_GROUPS[3])
    if not selected:
        raise ValueError("Select at least one character group.")
    if length < len(selected):
        raise ValueError("Length is too short for the selected character groups.")
    password_chars = [secrets.choice(group) for group in selected]
    all_chars = "".join(selected)
    password_chars.extend(secrets.choice(all_chars) for _ in range(length - len(password_chars)))
    # Fisher-Yates shuffle using the secure random generator.
    for index in range(len(password_chars) - 1, 0, -1):
        other = secrets.randbelow(index + 1)
        password_chars[index], password_chars[other] = password_chars[other], password_chars[index]
    return "".join(password_chars)


def print_report(report: dict) -> None:
    print(f"\nStrength: {report['label']} ({report['score']}/{report['maximum_score']})")
    labels = {
        "at_least_12_characters": "At least 12 characters",
        "lowercase": "Lowercase letter",
        "uppercase": "Uppercase letter",
        "digit": "Number",
        "special_character": "Special character",
    }
    for key, passed in report["checks"].items():
        print(f"  [{'OK' if passed else 'NO'}] {labels[key]}")
    if report["is_common"]:
        print("  [WARNING] This is a commonly used password.")
    if report["suggestions"]:
        print("Suggestions:")
        for suggestion in report["suggestions"]:
            print(" -", suggestion.replace("_", " "))


def run_checker() -> None:
    password = getpass.getpass("Enter a password (input is hidden): ")
    print_report(check_password(password))
    # Do not write the entered password to disk or logs.


def run_generator() -> None:
    raw_length = input("Password length (12-64, default 16): ").strip()
    length = 16 if not raw_length else int(raw_length)
    if not 12 <= length <= 64:
        raise ValueError("Choose a length from 12 to 64.")
    password = generate_password(length)
    print("\nGenerated password (store it in a trusted password manager):")
    print(password)


def main() -> None:
    while True:
        print("\n=== Password Tool ===")
        print("1. Check password strength")
        print("2. Generate a secure password")
        print("0. Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            run_checker()
        elif choice == "2":
            try:
                run_generator()
            except ValueError as error:
                print("Error:", error)
        elif choice == "0":
            print("Goodbye.")
            return
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
