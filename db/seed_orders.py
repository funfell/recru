import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "shop.db"


def seed_orders(conn: sqlite3.Connection) -> None:
    conn.executemany(
        "INSERT OR IGNORE INTO orders (id, customer_id, status) VALUES (?, ?, ?)",
        [
            (1, 1, "pending"),
            (2, 2, "pending"),
            (3, 3, "processing"),
            (4, 1, "shipped"),
        ],
    )

    conn.executemany(
        "INSERT OR IGNORE INTO order_items (id, order_id, product_id, quantity, unit_price) VALUES (?, ?, ?, ?, ?)",
        [
            (1, 1, 1, 1, 2999.99),
            (2, 1, 2, 2,   49.99),
            (3, 2, 3, 1,  149.99),
            (4, 2, 4, 1,  899.99),
            (5, 3, 2, 3,   49.99),
            (6, 4, 5, 1,   29.99),
        ],
    )
    conn.commit()


if __name__ == "__main__":
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON")
    seed_orders(conn)
    conn.close()
    print("Orders seeded.")
