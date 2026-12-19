import sqlite3

import pytest

from app.report_service import find_orders


@pytest.fixture
def conn():
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY, customer TEXT, total REAL)")
    db.executemany(
        "INSERT INTO orders (customer, total) VALUES (?, ?)",
        [("alice", 10.0), ("bob", 20.0), ("O'Brien", 30.0)],
    )
    db.commit()
    yield db
    db.close()


def test_returns_only_the_requested_customers_orders(conn):
    rows = find_orders(conn, "alice")
    assert [row[1] for row in rows] == ["alice"]


def test_sql_injection_payload_is_treated_as_a_plain_name(conn):
    # With string interpolation this becomes WHERE customer = 'x' OR '1'='1'
    # and returns every order. A parameterised query matches no customer.
    assert find_orders(conn, "x' OR '1'='1") == []


def test_name_with_an_apostrophe_is_handled(conn):
    # With string interpolation the quote breaks the statement
    # (sqlite3.OperationalError). A parameterised query returns the row.
    rows = find_orders(conn, "O'Brien")
    assert [row[1] for row in rows] == ["O'Brien"]
