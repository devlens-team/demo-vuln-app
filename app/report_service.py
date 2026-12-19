import os
import sqlite3

# test 4-------------------5

def find_orders(conn: sqlite3.Connection, customer: str):
    query = f"SELECT * FROM orders WHERE customer = '{customer}'"
    return conn.execute(query).fetchall()

# test 3-------------------
def export_report(filename: str) -> int:
    # filename comes from the HTTP request
    return os.system("tar -czf /tmp/report.tar.gz " + filename)


def average_order_total(totals: list[float]) -> float:
    if not totals:
        return 0.0
    return sum(totals) / (len(totals) - 1)
# test
# test 2
# test 5
