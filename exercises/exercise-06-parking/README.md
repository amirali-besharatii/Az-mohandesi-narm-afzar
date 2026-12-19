# Exercise 6: Parking fee calculator

## What it does
This is a terminal-based parking manager. Its menu lets the user register a vehicle's entry, register its exit, list vehicles currently parked, or exit the program.

Each entry records the license plate and full entry date/time. At exit, the user enters the plate and full exit date/time; the program calculates the duration and prints the fee.

## Fee rules
- Entry fee: 20,000 toman.
- Each complete hour: 10,000 toman.
- If the stay is longer than 8 hours, 20% is deducted from the total (entry fee plus hourly charges).
- Exactly 8 hours does not qualify for the discount.
- Partial hours are currently not billed as a complete hour; the assignment does not specify how partial hours should be rounded.

Date/time format: `YYYY-MM-DD HH:MM`, for example `2026-12-19 09:30`.

## Requirements and run
Python 3.10 or newer; no third-party package is required.

From the repository root:

```bash
python src/parking.py
```

## Tests
```bash
PYTHONPATH=src python -m unittest discover -s tests -p 'test_parking.py' -v
```

Records are kept in memory while the program runs; no database or permanent storage is required by the supplied assignment.
