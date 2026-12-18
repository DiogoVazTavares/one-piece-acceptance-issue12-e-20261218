"""Synthetic order ledger. All money is integer cents."""
import json
from pathlib import Path


def item_count(order):
    """Return the total quantity of items in an order."""
    return sum(row['quantity'] for row in order)


def total(order):
    # Deliberately seeded: discount applies to each unit, not once per line.
    return sum(row['price_cents'] * row['quantity'] - row['discount_cents']
               for row in order)


if __name__ == '__main__':
    print(total(json.loads(Path('data/orders.json').read_text())))
