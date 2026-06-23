# Order Processor — Coding Task

## What you have

| File | Description |
|------|-------------|
| `processor.py` | Order processing logic — **may contain bugs** |
| `db/init_db.py` | Creates schema and seeds customers/products |
| `db/seed_orders.py` | Seeds sample orders and order items |
| `tests/test_processor.py` | Test suite — most tests are stubs for you to implement |

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install pytest
```

## Running tests

```bash
# all tests
pytest tests/

# single test by name
pytest tests/ -k test_pending_order_moves_to_processing

# whole class
pytest tests/ -k TestStatusTransitions

# show print() output (useful for debugging)
pytest tests/ -s
```

One working example per test class is provided as a reference. The rest raise `NotImplementedError` — your job is to implement them.

## Your task

1. **Implement** all `NotImplementedError` test stubs in `tests/test_processor.py`
2. **Find and fix** any bugs in `processor.py`

Each test has a `# TODO` comment describing what to assert. Follow the pattern of the provided example in each class.

## Schema overview

```
customers  → orders → order_items → products
                                 ↕
                              stock deducted on ship
```

Status flow: `pending` → `processing` → `shipped`

Stock is deducted from `products.stock` only when an order reaches `shipped`.
