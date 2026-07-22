import unittest
from .solution import flatten_config


class TestFlattenConfig(unittest.TestCase):
    def test_nested_values_and_empty_dict(self):
        config = {
            'db': {'host': 'localhost', 'ports': [5432, 5433]},
            'feature_flags': {},
            'debug': False,
        }
        self.assertEqual(flatten_config(config), {
            'db.host': 'localhost',
            'db.ports': [5432, 5433],
            'feature_flags': {},
            'debug': False,
        })

    def test_invalid_key(self):
        with self.assertRaises(ValueError):
            flatten_config({'': 1})
        with self.assertRaises(ValueError):
            flatten_config({1: 'bad'})


if __name__ == '__main__':
    unittest.main()
