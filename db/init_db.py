import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "shop.db"


def init_db(db_path: Path | str = DB_PATH) -> sqlite3.Connection:
    conn = sqlite3.connect(db_path)
    conn.execute("PRAGMA foreign_keys = ON")
    _create_tables(conn)
    _seed_data(conn)
    conn.commit()
    return conn


def _create_tables(conn: sqlite3.Connection) -> None:
    conn.executescript("""
        CREATE TABLE IF NOT EXISTS customers (
            id      INTEGER PRIMARY KEY,
            name    TEXT    NOT NULL,
            email   TEXT    NOT NULL UNIQUE
        );

        CREATE TABLE IF NOT EXISTS products (
            id          INTEGER PRIMARY KEY,
            name        TEXT    NOT NULL,
            price       REAL    NOT NULL,
            stock       INTEGER NOT NULL DEFAULT 0
        );

        CREATE TABLE IF NOT EXISTS orders (
            id          INTEGER PRIMARY KEY,
            customer_id INTEGER NOT NULL REFERENCES customers(id),
            status      TEXT    NOT NULL DEFAULT 'pending',
            created_at  TEXT    NOT NULL DEFAULT (datetime('now'))
        );

        CREATE TABLE IF NOT EXISTS order_items (
            id          INTEGER PRIMARY KEY,
            order_id    INTEGER NOT NULL REFERENCES orders(id),
            product_id  INTEGER NOT NULL REFERENCES products(id),
            quantity    INTEGER NOT NULL,
            unit_price  REAL    NOT NULL
        );
    """)


def _seed_data(conn: sqlite3.Connection) -> None:
    conn.executemany(
        "INSERT OR IGNORE INTO customers (id, name, email) VALUES (?, ?, ?)",
        [
            (1, "Alice Kowalski",  "alice@example.com"),
            (2, "Bob Nowak",       "bob@example.com"),
            (3, "Carol Wiśniewska","carol@example.com"),
        ],
    )

    conn.executemany(
        "INSERT OR IGNORE INTO products (id, name, price, stock) VALUES (?, ?, ?, ?)",
        [
            (1, "Laptop",    2999.99, 10),
            (2, "Mouse",       49.99, 50),
            (3, "Keyboard",   149.99, 30),
            (4, "Monitor",    899.99,  5),
            (5, "USB Hub",     29.99,  0),
        ],
    )



if __name__ == "__main__":
    db_path = DB_PATH
    if db_path.exists():
        db_path.unlink()
    conn = init_db(db_path)
    conn.close()
    print(f"DB created: {db_path}")
