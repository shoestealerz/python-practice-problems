import unittest
from .data import EVENTS
from .solution import events


class TestEvents(unittest.TestCase):
    def test_same_timestamp_ordering(self):
        page = events(EVENTS, 950, 1000, 2)
        self.assertEqual([x['event_id'] for x in page['items']], ['e-11', 'e-10'])
        page = events(EVENTS, 950, 1000, 2, page['next_cursor'])
        self.assertEqual([x['event_id'] for x in page['items']], ['e-14', 'e-13'])

    def test_window_is_inclusive(self):
        page = events(EVENTS, 900, 900, 10)
        self.assertEqual([x['event_id'] for x in page['items']], ['e-15'])


if __name__ == '__main__':
    unittest.main()
