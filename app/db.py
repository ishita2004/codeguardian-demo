"""Data access. All queries are parameterised."""

import sqlite3

DB_PATH = "shop.db"


def connect() -> sqlite3.Connection:
    return sqlite3.connect(DB_PATH)


def find_product(name: str) -> list[tuple]:
    with connect() as conn:
        cur = conn.execute("SELECT id, name, price FROM products WHERE name = ?", (name,))
        return cur.fetchall()


def add_product(name: str, price: float) -> None:
    with connect() as conn:
        conn.execute("INSERT INTO products (name, price) VALUES (?, ?)", (name, price))
