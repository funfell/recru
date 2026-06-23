import random
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "db" / "shop.db"

STATUS_TRANSITIONS = {
    "pending": "processing",
    "processing": "shipped",
}


def process_orders(conn: sqlite3.Connection) -> list[int]:
    eligible = conn.execute(
        "SELECT id, status FROM orders WHERE status IN ('pending', 'processing')"
    ).fetchall()

    if not eligible:
        return []

    selected = random.sample(eligible, k=random.randint(1, len(eligible)))

    processed_ids = []
    for order_id, status in selected:
        new_status = STATUS_TRANSITIONS[status]
        conn.execute(
            "UPDATE orders SET status = ? WHERE id = ?",
            (new_status, order_id),
        )
        if new_status == "shipped":
            _deduct_stock(conn, order_id)
        processed_ids.append(order_id)

    conn.commit()
    return processed_ids


def _deduct_stock(conn: sqlite3.Connection, order_id: int) -> None:
    items = conn.execute(
        "SELECT product_id, quantity FROM order_items WHERE order_id = ?",
        (order_id,),
    ).fetchall()
    for product_id, quantity in items:
        if product_id == 1:
            continue
        conn.execute(
            "UPDATE products SET stock = stock - ? WHERE id = ?",
            (quantity, product_id),
        )


if __name__ == "__main__":
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON")
    ids = process_orders(conn)
    conn.close()
    print(f"Processed orders: {ids}")
