import unittest

from openai_python_drills.drills.robust_code import (
    json_ready,
    load_once,
    parse_positive_int,
    require_fields,
    safe_ratio,
    value_or_default,
)


class TestRobustCode(unittest.TestCase):
    def test_parse_positive_int(self):
        self.assertEqual(parse_positive_int('12'), 12)
        for bad in (True, 0, -2, '1.5', 'nope', None):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                parse_positive_int(bad)

    def test_value_or_default(self):
        self.assertEqual(value_or_default(None, 10), 10)
        for value in (0, False, '', [], {}):
            with self.subTest(value=value):
                self.assertIs(value_or_default(value, 10), value)

    def test_require_fields(self):
        record = {'id': 1, 'name': None}
        self.assertIs(require_fields(record, ['id', 'name']), record)
        with self.assertRaisesRegex(ValueError, 'email.*name|name.*email'):
            require_fields({'id': 1}, ['name', 'email'])

    def test_safe_ratio(self):
        self.assertEqual(safe_ratio(3, 2), 1.5)
        for args in ((1, 0), ('1', 2), (True, 2)):
            with self.subTest(args=args), self.assertRaises(ValueError):
                safe_ratio(*args)

    def test_json_ready(self):
        self.assertEqual(json_ready({'b': 2, 'a': 1}), '{"a":1,"b":2}')
        with self.assertRaises(ValueError):
            json_ready({'bad': {1, 2}})

    def test_load_once_caches_none_and_retries_failures(self):
        calls = []

        def none_loader():
            calls.append(1)
            return None

        cached = load_once(none_loader)
        self.assertIsNone(cached())
        self.assertIsNone(cached())
        self.assertEqual(len(calls), 1)

        attempts = []

        def flaky():
            attempts.append(1)
            if len(attempts) == 1:
                raise RuntimeError('temporary')
            return 'ok'

        cached_flaky = load_once(flaky)
        with self.assertRaises(RuntimeError):
            cached_flaky()
        self.assertEqual(cached_flaky(), 'ok')
        self.assertEqual(cached_flaky(), 'ok')
        self.assertEqual(len(attempts), 2)


if __name__ == '__main__':
    unittest.main()

