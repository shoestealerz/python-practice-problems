import unittest

from openai_python_drills.drills.collections import (
    first_duplicate,
    group_records,
    inverted_index,
    merge_count_maps,
    normalized_counts,
    shortest_path_length,
)


class TestCollections(unittest.TestCase):
    def test_normalized_counts(self):
        self.assertEqual(normalized_counts([' Cat ', 'cat', '', 'DOG']), {'cat': 2, 'dog': 1})

    def test_group_records(self):
        records = [{'id': 1, 'team': 'a'}, {'id': 2, 'team': 'b'}, {'id': 3, 'team': 'a'}]
        self.assertEqual(group_records(records, 'team'), {
            'a': [records[0], records[2]], 'b': [records[1]],
        })

    def test_first_duplicate(self):
        self.assertEqual(first_duplicate([4, 2, 1, 2, 4]), 2)
        self.assertIsNone(first_duplicate([1, 2, 3]))

    def test_inverted_index(self):
        docs = {'b': 'Blue sky', 'a': 'blue blue ocean'}
        self.assertEqual(inverted_index(docs), {'blue': ['a', 'b'], 'ocean': ['a'], 'sky': ['b']})

    def test_shortest_path_length(self):
        graph = {'a': ['b', 'c'], 'b': ['d'], 'c': ['d'], 'd': []}
        self.assertEqual(shortest_path_length(graph, 'a', 'd'), 2)
        self.assertEqual(shortest_path_length(graph, 'a', 'a'), 0)
        self.assertIsNone(shortest_path_length(graph, 'd', 'a'))

    def test_merge_count_maps(self):
        left = {'a': 2, 'b': -1}
        right = {'a': 1, 'b': 1}
        self.assertEqual(merge_count_maps(left, right), {'a': 3})
        self.assertEqual(left, {'a': 2, 'b': -1})


if __name__ == '__main__':
    unittest.main()

