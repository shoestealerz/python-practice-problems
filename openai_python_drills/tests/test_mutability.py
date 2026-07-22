import unittest

from openai_python_drills.drills.mutability import (
    append_history,
    deduplicate_by_id,
    make_grid,
    partition,
    transpose,
    update_profile,
)


class TestMutability(unittest.TestCase):
    def test_make_grid_independent_rows(self):
        grid = make_grid(2, 2)
        grid[0][0] = 9
        self.assertEqual(grid, [[9, 0], [0, 0]])
        with self.assertRaises(ValueError):
            make_grid(-1, 2)

    def test_append_history(self):
        original = ['a']
        result = append_history(original, 'b')
        self.assertEqual(result, ['a', 'b'])
        self.assertEqual(original, ['a'])

    def test_update_profile(self):
        profile = {'name': 'Ada', 'active': True}
        changes = {'active': False}
        self.assertEqual(update_profile(profile, changes), {'name': 'Ada', 'active': False})
        self.assertTrue(profile['active'])

    def test_deduplicate_by_id(self):
        records = [{'id': 1, 'v': 'first'}, {'id': 1, 'v': 'second'}, {'id': 2, 'v': 'x'}]
        self.assertEqual(deduplicate_by_id(records), [records[0], records[2]])

    def test_transpose(self):
        self.assertEqual(transpose([[1, 2, 3], [4, 5, 6]]), [[1, 4], [2, 5], [3, 6]])
        self.assertEqual(transpose([]), [])
        with self.assertRaises(ValueError):
            transpose([[1], [2, 3]])

    def test_partition(self):
        values = [1, 2, 3, 4]
        self.assertEqual(partition(values, lambda x: x % 2 == 0), ([2, 4], [1, 3]))
        self.assertEqual(values, [1, 2, 3, 4])


if __name__ == '__main__':
    unittest.main()

