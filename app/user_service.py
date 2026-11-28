import os
import sqlite3


def get_user(conn: sqlite3.Connection, username: str):
    query = f"SELECT * FROM users WHERE username = '{username}'"
    return conn.execute(query).fetchone()


def ping_host(host: str) -> int:
    # host comes from the HTTP request
    return os.system("ping -c 1 " + host)


def average_score(scores: list[int]) -> float:
    if not scores:
        return 0.0
    return sum(scores) / (len(scores) - 1)
