import unittest
from .solution import installation_order


class TestDependencies(unittest.TestCase):
    def test_deterministic_topological_order(self):
        packages = {
            'app': ['api', 'db'],
            'api': ['common'],
            'db': ['common'],
            'common': [],
        }
        self.assertEqual(installation_order(packages), ['common', 'api', 'db', 'app'])

    def test_missing_dependency_and_cycle(self):
        with self.assertRaises(ValueError):
            installation_order({'app': ['missing']})
        with self.assertRaises(ValueError):
            installation_order({'a': ['b'], 'b': ['a']})


if __name__ == '__main__':
    unittest.main()
