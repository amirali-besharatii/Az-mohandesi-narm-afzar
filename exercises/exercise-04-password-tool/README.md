# Exercise 4: Password checker and generator

## What it does
The terminal program checks these required conditions:
- At least 8 characters
- At least one lowercase English letter
- At least one uppercase English letter
- At least one digit
- At least one special character

If any required condition is missing, the password is reported as **weak**, the missing conditions are listed, and a random strong password meeting all requirements is suggested automatically. The program also warns about a small list of commonly used passwords.

The generator uses Python's `secrets` module and includes all four character groups.

## Requirements
Python 3.10 or newer. No third-party package is required.

## Run
From the repository root:

```bash
python src/password_tool.py
```

Choose option 1 to check a password, option 2 to generate one, or 0 to exit. Password input is hidden while typing and is not saved by the program.

## Tests
```bash
PYTHONPATH=src python -m unittest discover -s tests -p 'test_exercise_04_password_tool.py' -v
```
