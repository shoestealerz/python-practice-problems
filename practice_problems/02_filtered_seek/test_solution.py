import unittest
from .data import ITEMS
from .solution import search


class TestSearch(unittest.TestCase):
    def test_filter_and_tiebreaker(self):
        page = search(ITEMS, category='office', min_price=40, page_size=2)
        self.assertEqual([x['id'] for x in page['items']], ['p1', 'p6'])
        page = search(ITEMS, category='office', min_price=40, page_size=2,
                      cursor=page['next_cursor'])
        self.assertEqual([x['id'] for x in page['items']], ['p3', 'p2'])

    def test_cursor_belongs_to_same_query(self):
        cursor = search(ITEMS, category='office', page_size=1)['next_cursor']
        with self.assertRaises(ValueError):
            search(ITEMS, category='kitchen', page_size=1, cursor=cursor)


if __name__ == '__main__':
    unittest.main()
