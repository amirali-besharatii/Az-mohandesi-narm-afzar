"""Password strength checker and secure password generator."""
from __future__ import annotations

import getpass
import secrets
import string

MIN_PASSWORD_LENGTH = 8
COMMON_PASSWORDS = {
    "password", "password123", "123456789", "qwerty123",
    "admin123", "letmein", "welcome123",
}
CHARACTER_GROUPS = (
    string.ascii_lowercase,
    string.ascii_uppercase,
    string.digits,
    "!@#$%^&*()-_=+[]{};:,.?/",
)


def check_password(password: str) -> dict:
    """Check all four required character groups and the minimum length."""
    checks = {
        "at_least_8_characters": len(password) >= MIN_PASSWORD_LENGTH,
        "lowercase": any(char in string.ascii_lowercase for char in password),
        "uppercase": any(char in string.ascii_uppercase for char in password),
        "digit": any(char in string.digits for char in password),
        "special_character": any(char in CHARACTER_GROUPS[3] for char in password),
    }
    common = password.casefold() in COMMON_PASSWORDS
    passed_all = all(checks.values()) and not common
    suggestions = [name for name, passed in checks.items() if not passed]
    if common:
        suggestions.append("avoid_common_passwords")
    return {
        "score": sum(checks.values()),
        "maximum_score": len(checks),
        "label": "strong" if passed_all else "weak",
        "checks": checks,
        "is_common": common,
        "suggestions": suggestions,
    }


def generate_password(length: int = 16, use_lower: bool = True,
                      use_upper: bool = True, use_digits: bool = True,
                      use_special: bool = True) -> str:
    """Generate a random password; the default includes every required group."""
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
    if length < max(MIN_PASSWORD_LENGTH, len(selected)):
        raise ValueError("Password length must be at least 8 characters.")
    password_chars = [secrets.choice(group) for group in selected]
    all_chars = "".join(selected)
    password_chars.extend(secrets.choice(all_chars) for _ in range(length - len(password_chars)))
    for index in range(len(password_chars) - 1, 0, -1):
        other = secrets.randbelow(index + 1)
        password_chars[index], password_chars[other] = password_chars[other], password_chars[index]
    return "".join(password_chars)


def print_report(report: dict) -> None:
    print(f"\\nStrength: {report['label']} ({report['score']}/{report['maximum_score']})")
    labels = {
        "at_least_8_characters": "At least 8 characters",
        "lowercase": "Lowercase English letter",
        "uppercase": "Uppercase English letter",
        "digit": "Number",
        "special_character": "Special character",
    }
    for key, passed in report["checks"].items():
        print(f"  [{'OK' if passed else 'NO'}] {labels[key]}")
    if report["is_common"]:
        print("  [WARNING] This is a commonly used password.")
    if report["suggestions"]:
        print("Missing requirements:")
        for suggestion in report["suggestions"]:
            print(" -", suggestion.replace("_", " "))


def run_checker() -> None:
    password = getpass.getpass("Enter a password (input is hidden): ")
    report = check_password(password)
    print_report(report)
    if report["label"] == "weak":
        suggestion = generate_password()
        print("\\nSuggested secure password:")
        print(suggestion)
    # The entered password is never written to disk or logs.


def run_generator() -> None:
    raw_length = input("Password length (8-64, default 16): ").strip()
    length = 16 if not raw_length else int(raw_length)
    if not 8 <= length <= 64:
        raise ValueError("Choose a length from 8 to 64.")
    print("\\nGenerated password:")
    print(generate_password(length))


def main() -> None:
    while True:
        print("\\n=== Password Tool ===")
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
