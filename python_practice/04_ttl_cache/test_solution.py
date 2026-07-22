import unittest
from .solution import make_cache


class TestTTLCache(unittest.TestCase):
    def test_hit_and_expiration(self):
        now = [100.0]
        calls = []
        cache = make_cache(10, lambda: now[0])

        def load():
            calls.append(1)
            return 'value-' + str(len(calls))

        self.assertEqual(cache.get('x', load), 'value-1')
        self.assertEqual(cache.get('x', load), 'value-1')
        now[0] = 110.0
        self.assertEqual(cache.get('x', load), 'value-2')
        self.assertEqual(len(calls), 2)

    def test_failed_load_is_not_cached(self):
        cache = make_cache(10, lambda: 0)
        with self.assertRaises(RuntimeError):
            cache.get('x', lambda: (_ for _ in ()).throw(RuntimeError('boom')))
        self.assertEqual(cache.get('x', lambda: 'recovered'), 'recovered')


if __name__ == '__main__':
    unittest.main()
