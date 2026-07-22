import unittest
from .data import INITIAL, TRANSACTIONS
from .solution import reconcile


class TestInventory(unittest.TestCase):
    def test_reconciliation(self):
        self.assertEqual(reconcile(INITIAL, TRANSACTIONS), {
            'keyboard': 7, 'monitor': 3, 'mouse': 8, 'webcam': 5,
        })
        self.assertEqual(INITIAL, {'mouse': 10, 'keyboard': 4, 'monitor': 2})

    def test_cannot_ship_more_than_available(self):
        with self.assertRaises(ValueError):
            reconcile({'a': 1}, [{'product': 'a', 'operation': 'ship', 'quantity': 2}])


if __name__ == '__main__':
    unittest.main()
