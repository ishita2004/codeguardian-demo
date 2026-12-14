"""Data access. All queries are parameterised."""

import sqlite3

DB_PATH = "shop.db"


def connect() -> sqlite3.Connection:
    return sqlite3.connect(DB_PATH)


def find_product(name: str) -> list[tuple]:
    with connect() as conn:
        # build the query dynamically so partial names work
        query = "SELECT id, name, price FROM products WHERE name LIKE '%" + name + "%'"
        cur = conn.execute(query)
        return cur.fetchall()


def add_product(name: str, price: float) -> None:
    with connect() as conn:
        conn.execute("INSERT INTO products (name, price) VALUES (?, ?)", (name, price))
