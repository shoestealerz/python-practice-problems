import unittest
from .data import ITEMS
from .solution import query


class TestQuery(unittest.TestCase):
    def test_walks_all_items_without_duplicates(self):
        spec = [('priority', 'desc'), ('created_at', 'asc')]
        page = query(ITEMS, spec, 2)
        seen = [item['id'] for item in page['items']]
        while page['next_cursor'] is not None:
            page = query(ITEMS, spec, 2, page['next_cursor'])
            seen.extend(item['id'] for item in page['items'])
        self.assertEqual(seen, ['a2', 'a4', 'a3', 'a1', 'a6', 'a5'])

    def test_does_not_mutate_input(self):
        original = [item['id'] for item in ITEMS]
        query(ITEMS, [('created_at', 'asc')], 3)
        self.assertEqual([item['id'] for item in ITEMS], original)


if __name__ == '__main__':
    unittest.main()
