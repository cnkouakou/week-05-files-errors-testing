import json

import pytest

from expense_tracker import (
    load_contacts,
    parse_positive_int,
    save_contacts,
    total_by_category,
)


def write_csv(tmp_path, rows):
    path = tmp_path / "expenses.csv"
    path.write_text("date,category,amount\n" + rows, encoding="utf-8")
    return path


def test_total_by_category_sums_amounts(tmp_path):
    path = write_csv(
        tmp_path,
        "2026-01-03,Food,12.50\n"
        "2026-01-04,Transport,3.25\n"
        "2026-01-05,Food,7.50\n",
    )
    assert total_by_category(path) == {"Food": 20.0, "Transport": 3.25}


def test_total_by_category_header_only_is_empty(tmp_path):
    path = write_csv(tmp_path, "")
    assert total_by_category(path) == {}


def test_total_by_category_single_row(tmp_path):
    path = write_csv(tmp_path, "2026-02-01,Books,15.00\n")
    assert total_by_category(path) == {"Books": 15.0}


def test_total_by_category_fractional_amounts(tmp_path):
    path = write_csv(
        tmp_path,
        "2026-03-01,Food,0.10\n2026-03-02,Food,0.20\n",
    )
    totals = total_by_category(path)
    assert totals["Food"] == pytest.approx(0.30)


CONTACTS = [
    {"name": "Ada Lovelace", "phone": "555-0100", "email": "ada@example.com"},
    {"name": "Alan Turing", "phone": "555-0101", "email": "alan@example.com"},
]


def test_contacts_round_trip(tmp_path):
    path = tmp_path / "contacts.json"
    save_contacts(CONTACTS, path)
    assert load_contacts(path) == CONTACTS


def test_contacts_empty_list_round_trip(tmp_path):
    path = tmp_path / "empty.json"
    save_contacts([], path)
    assert load_contacts(path) == []


def test_save_contacts_writes_valid_json(tmp_path):
    path = tmp_path / "contacts.json"
    save_contacts(CONTACTS, path)
    assert json.loads(path.read_text(encoding="utf-8")) == CONTACTS


def test_parse_positive_int_basic():
    assert parse_positive_int("42") == 42
    assert parse_positive_int("1") == 1


def test_parse_positive_int_ignores_whitespace():
    assert parse_positive_int("  7 \n") == 7


@pytest.mark.parametrize(
    "bad", ["abc", "", " ", "3.5", "-3", "0", "1e3", "12a"]
)
def test_parse_positive_int_rejects_bad_input(bad):
    with pytest.raises(ValueError):
        parse_positive_int(bad)
