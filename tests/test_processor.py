import sqlite3
import pytest

from db.init_db import init_db
from db.seed_orders import seed_orders
from processor import process_orders

VALID_STATUSES = {"pending", "processing", "shipped"}
STATUS_TRANSITIONS = {"pending": "processing", "processing": "shipped"}


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------

@pytest.fixture
def conn():
    """In-memory DB, fresh for every test — customers and products seeded, orders empty."""
    connection = init_db(":memory:")
    yield connection
    connection.close()


@pytest.fixture
def conn_with_orders(conn):
    """In-memory DB with orders and order_items seeded on top of conn."""
    seed_orders(conn)
    yield conn


# ---------------------------------------------------------------------------
# Status transition tests
# ---------------------------------------------------------------------------

class TestStatusTransitions:

    def test_pending_order_moves_to_processing(self, conn):
        conn.execute("INSERT INTO orders (id, customer_id, status) VALUES (1, 1, 'pending')")
        conn.commit()

        process_orders(conn)

        row = conn.execute("SELECT status FROM orders WHERE id = 1").fetchone()
        assert row[0] == "processing"

    def test_processing_order_moves_to_shipped(self, conn):
        # TODO:
        # 1. Insert single processing order (with order_items)
        # 2. Run process_orders
        # 3. Assert order status is now 'shipped'
        raise NotImplementedError

    def test_shipped_order_is_not_reprocessed(self, conn_with_orders):
        # TODO:
        # 1. Note which orders are already 'shipped' before run
        # 2. Run process_orders (possibly multiple times)
        # 3. Assert shipped orders remain 'shipped' and were never changed
        raise NotImplementedError

    def test_order_cannot_skip_status(self, conn_with_orders):
        # TODO:
        # 1. Run process_orders
        # 2. For every order that changed status, assert new status
        #    is exactly one step forward from old status
        raise NotImplementedError


# ---------------------------------------------------------------------------
# Stock deduction tests
# ---------------------------------------------------------------------------

class TestStockDeduction:

    def test_stock_reduced_when_order_shipped(self, conn):
        # TODO:
        # 1. Insert processing order with known product quantities
        # 2. Record stock levels before run
        # 3. Run process_orders
        # 4. If order reached 'shipped', assert each product stock decreased
        #    by exact ordered quantity
        raise NotImplementedError

    def test_stock_not_reduced_for_pending_transition(self, conn):
        conn.execute("INSERT INTO orders (id, customer_id, status) VALUES (1, 1, 'pending')")
        conn.execute("INSERT INTO order_items (order_id, product_id, quantity, unit_price) VALUES (1, 2, 5, 49.99)")
        conn.commit()

        stock_before = conn.execute("SELECT stock FROM products WHERE id = 2").fetchone()[0]

        process_orders(conn)

        stock_after = conn.execute("SELECT stock FROM products WHERE id = 2").fetchone()[0]
        assert stock_after == stock_before

    def test_stock_deducted_per_product(self, conn):
        # TODO:
        # 1. Insert processing order containing multiple products
        # 2. Record per-product stock before run
        # 3. Run process_orders until order ships (or force it)
        # 4. Assert each product's stock reduced by its ordered quantity individually
        #    Hint: check EVERY product in the order, not just the total
        raise NotImplementedError


# ---------------------------------------------------------------------------
# Randomness / selection tests
# ---------------------------------------------------------------------------

class TestRandomSelection:

    def test_at_least_one_order_processed(self, conn_with_orders):
        processed_ids = process_orders(conn_with_orders)

        assert len(processed_ids) >= 1

    def test_returns_processed_order_ids(self, conn_with_orders):
        # TODO:
        # 1. Run process_orders, capture returned ids
        # 2. Assert every returned id exists in orders table
        # 3. Assert every returned order actually changed status
        raise NotImplementedError

    def test_no_eligible_orders_returns_empty(self, conn):
        # TODO:
        # 1. Insert only shipped orders (no pending/processing)
        # 2. Run process_orders
        # 3. Assert return value is empty list
        raise NotImplementedError


# ---------------------------------------------------------------------------
# Edge cases
# ---------------------------------------------------------------------------

class TestEdgeCases:

    def test_empty_orders_table(self, conn):
        result = process_orders(conn)

        assert result == []

    def test_order_with_out_of_stock_product(self, conn):
        # TODO:
        # 1. Insert processing order for product with stock=0
        # 2. Run process_orders
        # 3. Decide and assert: should stock go negative or be blocked?
        raise NotImplementedError
