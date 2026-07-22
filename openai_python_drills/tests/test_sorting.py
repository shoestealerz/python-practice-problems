import unittest

from openai_python_drills.drills.sorting import (
    binary_search_left,
    earliest_available,
    merge_intervals,
    nulls_last,
    rank_records,
    top_k_frequent,
)


class TestSorting(unittest.TestCase):
    def test_rank_records(self):
        records = [
            {'id': 'b', 'score': 9, 'created_at': 1},
            {'id': 'a', 'score': 9, 'created_at': 1},
            {'id': 'c', 'score': 10, 'created_at': 3},
        ]
        self.assertEqual([r['id'] for r in rank_records(records)], ['c', 'a', 'b'])
        self.assertEqual([r['id'] for r in records], ['b', 'a', 'c'])

    def test_nulls_last(self):
        self.assertEqual(nulls_last([3, None, 1, None, 2]), [1, 2, 3, None, None])

    def test_top_k_frequent(self):
        self.assertEqual(top_k_frequent([3, 3, 2, 2, 1], 2), [2, 3])
        self.assertEqual(top_k_frequent([1], 0), [])

    def test_merge_intervals(self):
        intervals = [[5, 7], [1, 3], [3, 4], [10, 10]]
        self.assertEqual(merge_intervals(intervals), [[1, 4], [5, 7], [10, 10]])
        self.assertEqual(intervals, [[5, 7], [1, 3], [3, 4], [10, 10]])

    def test_binary_search_left(self):
        self.assertEqual(binary_search_left([1, 2, 2, 2, 4], 2), 1)
        self.assertEqual(binary_search_left([1, 2, 4], 3), -1)

    def test_earliest_available(self):
        tasks = [
            {'name': 'beta', 'due_at': 2, 'priority': 3},
            {'name': 'alpha', 'due_at': 2, 'priority': 3},
            {'name': 'urgent', 'due_at': 1, 'priority': 1},
        ]
        self.assertEqual([x['name'] for x in earliest_available(tasks)], ['urgent', 'alpha', 'beta'])


if __name__ == '__main__':
    unittest.main()

