import sqlite3

import pytest

from app.inventory_service import find_products


@pytest.fixture
def conn():
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE products (id INTEGER PRIMARY KEY, category TEXT, name TEXT)")
    db.executemany(
        "INSERT INTO products (category, name) VALUES (?, ?)",
        [("books", "novel"), ("games", "chess"), ("kid's toys", "blocks")],
    )
    db.commit()
    yield db
    db.close()


def test_returns_only_the_requested_category(conn):
    rows = find_products(conn, "books")
    assert [row[2] for row in rows] == ["novel"]


def test_sql_injection_payload_is_treated_as_a_plain_name(conn):
    # With string interpolation this becomes WHERE category = 'x' OR '1'='1'
    # and returns every product. A parameterised query matches no category.
    assert find_products(conn, "x' OR '1'='1") == []


def test_category_with_an_apostrophe_is_handled(conn):
    # With string interpolation the quote breaks the statement
    # (sqlite3.OperationalError). A parameterised query returns the row.
    rows = find_products(conn, "kid's toys")
    assert [row[2] for row in rows] == ["blocks"]
