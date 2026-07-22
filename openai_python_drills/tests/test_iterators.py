import unittest

from openai_python_drills.drills.iterators import (
    chunked,
    flatten_one_level,
    pairwise,
    round_robin,
    running_totals,
    take_until,
)


class TestIterators(unittest.TestCase):
    def test_chunked(self):
        self.assertEqual(list(chunked(iter(range(5)), 2)), [[0, 1], [2, 3], [4]])
        with self.assertRaises(ValueError):
            list(chunked([], 0))

    def test_pairwise(self):
        self.assertEqual(list(pairwise(iter([1, 2, 3]))), [(1, 2), (2, 3)])
        self.assertEqual(list(pairwise([1])), [])

    def test_flatten_one_level(self):
        self.assertEqual(list(flatten_one_level([[1, 2], (), [3]])), [1, 2, 3])

    def test_running_totals(self):
        self.assertEqual(list(running_totals([2, -1, 4])), [2, 1, 5])

    def test_take_until(self):
        self.assertEqual(list(take_until([1, 2, 3, 4], lambda x: x >= 3)), [1, 2])

    def test_round_robin(self):
        self.assertEqual(list(round_robin([1, 2, 3], ['a'])), [1, 'a', 2, 3])


if __name__ == '__main__':
    unittest.main()

