"""Week 5: expense totals from CSV, contacts as JSON, robust input.

Complete the functions below. Each stub raises NotImplementedError
until you implement it.
"""

import csv  # noqa: F401  (you will want these two)
import json  # noqa: F401


def total_by_category(csv_path):
    """Read an expenses CSV file and return the total spent per category.

    The file has a header row ``date,category,amount`` with one
    expense per line. Returns a dict mapping each category (str) to
    the total amount for it (float).

    Example file:
        date,category,amount
        2026-01-03,Food,12.50
        2026-01-04,Transport,3.25
        2026-01-05,Food,7.50

    returns ``{"Food": 20.0, "Transport": 3.25}``. A file containing
    only the header row returns an empty dict.
    """
    raise NotImplementedError


def save_contacts(contacts, path):
    """Save ``contacts`` — a list of dicts like
    ``{"name": "Ada", "phone": "555-0100", "email": "ada@example.com"}``
    — to the file at ``path`` as JSON.
    """
    raise NotImplementedError


def load_contacts(path):
    """Load and return the list of contact dicts that ``save_contacts``
    wrote to ``path``. The returned list equals the saved one.
    """
    raise NotImplementedError


def parse_positive_int(text):
    """Convert user-typed ``text`` to a positive int.

    Surrounding whitespace is ignored. Raises ValueError if the text
    is not a whole number, or is zero or negative.

    Examples:
        parse_positive_int("42")   -> 42
        parse_positive_int(" 7 ")  -> 7
        parse_positive_int("abc")  raises ValueError
        parse_positive_int("3.5")  raises ValueError
        parse_positive_int("-3")   raises ValueError
        parse_positive_int("0")    raises ValueError
    """
    raise NotImplementedError
