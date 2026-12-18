import unittest
from ledger import item_count, total


class LedgerTests(unittest.TestCase):
    def test_item_count_empty(self):
        self.assertEqual(item_count([]), 0)

    def test_item_count_sums_quantities(self):
        self.assertEqual(item_count([dict(quantity=2), dict(quantity=3)]), 5)

    def test_empty(self):
        self.assertEqual(total([]), 0)

    def test_single_unit_discount(self):
        self.assertEqual(total([dict(price_cents=1000, quantity=1, discount_cents=100)]), 900)

    def test_quantity_without_discount(self):
        self.assertEqual(total([dict(price_cents=1000, quantity=3, discount_cents=0)]), 3000)
