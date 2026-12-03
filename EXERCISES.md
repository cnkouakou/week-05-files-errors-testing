# Week 5 — Files, Errors and Testing

This week your programs talk to the outside world: files on disk, input that cannot be trusted, and tests that check your own code. Everything lives in `expense_tracker.py` unless said otherwise.

## Exercise 1 — Expense summary from a CSV file

Complete `total_by_category(csv_path)`. The CSV file has a header row `date,category,amount`, one expense per line. Return a dict mapping each category to the total amount spent in it (a float). A file with only the header row returns an empty dict.

## Exercise 2 — Save and load the contact book as JSON

Complete `save_contacts(contacts, path)` and `load_contacts(path)` so your Week 3 contact book — a list of dicts like `{"name": "Ada", "phone": "555-0100", "email": "ada@example.com"}` — round-trips through a JSON file unchanged: what you load back is exactly what you saved.

## Exercise 3 — Make input bullet-proof

Complete `parse_positive_int(text)`: it converts text typed by a user into a positive `int`, ignoring surrounding whitespace, and raises `ValueError` for anything else (letters, decimals, zero, negatives, empty text).

Then use it: go back to your Week 2 guessing game and route the player's guesses through `parse_positive_int` inside a `try/except ValueError`, so typing "abc" prints a friendly message instead of crashing the game.

## Exercise 4 — Write 5 pytest tests for last week's `utils.py`

Copy your Week 4 `utils.py` into this week's folder, then write at least 5 tests for it in a new file `tests/test_my_utils.py`. Cover, for example: password length and allowed characters, the day before vs. the day of a birthday for `age_on`, and a past date for `days_until`. Writing the tests is the exercise — they should all pass against your Week 4 code.

## Deliverable

An expense tracker that reads a CSV, reports totals by category, and has passing tests: Exercises 1–3 working in `expense_tracker.py`, plus your own tests from Exercise 4.

## Run the self-check tests

From this week's folder:

```
python -m pytest
```

All tests — the provided ones and yours — should pass when the exercises are complete.

## Submit

Push your work to your copy of this week's repository before the next session.
