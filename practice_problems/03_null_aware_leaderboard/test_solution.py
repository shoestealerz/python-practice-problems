import unittest
from .data import PLAYERS
from .solution import leaderboard


class TestLeaderboard(unittest.TestCase):
    def test_order_and_nulls(self):
        page = leaderboard(PLAYERS, 3)
        self.assertEqual([x['username'] for x in page['items']], ['lina', 'rhea', 'kai'])
        page = leaderboard(PLAYERS, 3, page['next_cursor'])
        self.assertEqual([x['username'] for x in page['items']], ['mira', 'omar'])

    def test_bad_cursor(self):
        with self.assertRaises(ValueError):
            leaderboard(PLAYERS, 2, 'not-a-real-cursor')


if __name__ == '__main__':
    unittest.main()
