import sqlite3


def find_products(conn: sqlite3.Connection, category: str):
    # category comes from the HTTP request
    query = f"SELECT * FROM products WHERE category = '{category}'"
    return conn.execute(query).fetchall()
